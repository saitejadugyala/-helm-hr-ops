from fastapi import APIRouter, HTTPException, Request
from typing import List
from datetime import datetime

from models.task import Task, TaskCreate, TaskUpdate
from utils.business_logic import recalculate_all_workloads

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=Task)
async def create_task(task: TaskCreate, request: Request):
    """Create a new task"""
    db = request.state.db
    task_obj = Task(**task.model_dump())
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = task_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    
    await db.tasks.insert_one(doc)
    
    # Recalculate workloads for assigned team members
    await recalculate_all_workloads(db)
    
    return task_obj


@router.get("/", response_model=List[Task])
async def get_tasks(request: Request):
    """Get all tasks"""
    db = request.state.db
    tasks = await db.tasks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for task in tasks:
        if isinstance(task.get('created_at'), str):
            task['created_at'] = datetime.fromisoformat(task['created_at'])
        if isinstance(task.get('updated_at'), str):
            task['updated_at'] = datetime.fromisoformat(task['updated_at'])
    
    return tasks


@router.get("/{task_id}", response_model=Task)
async def get_task(task_id: str, request: Request):
    """Get a specific task by ID"""
    db = request.state.db
    task = await db.tasks.find_one({"id": task_id}, {"_id": 0})
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(task.get('created_at'), str):
        task['created_at'] = datetime.fromisoformat(task['created_at'])
    if isinstance(task.get('updated_at'), str):
        task['updated_at'] = datetime.fromisoformat(task['updated_at'])
    
    return task


@router.put("/{task_id}", response_model=Task)
async def update_task(task_id: str, task_update: TaskUpdate, request: Request):
    """Update a task"""
    db = request.state.db
    # Get existing task
    existing_task = await db.tasks.find_one({"id": task_id}, {"_id": 0})
    if not existing_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Update only provided fields
    update_data = task_update.model_dump(exclude_unset=True)
    update_data['updated_at'] = datetime.now().isoformat()
    
    await db.tasks.update_one(
        {"id": task_id},
        {"$set": update_data}
    )
    
    # Recalculate workloads if assignees or estimated_hours changed
    if 'assignees' in update_data or 'estimated_hours' in update_data or 'status' in update_data:
        await recalculate_all_workloads(db)
    
    # Get updated task
    updated_task = await db.tasks.find_one({"id": task_id}, {"_id": 0})
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(updated_task.get('created_at'), str):
        updated_task['created_at'] = datetime.fromisoformat(updated_task['created_at'])
    if isinstance(updated_task.get('updated_at'), str):
        updated_task['updated_at'] = datetime.fromisoformat(updated_task['updated_at'])
    
    return updated_task


@router.delete("/{task_id}")
async def delete_task(task_id: str, request: Request):
    """Delete a task"""
    db = request.state.db
    result = await db.tasks.delete_one({"id": task_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Recalculate workloads after deleting task
    await recalculate_all_workloads(db)
    
    return {"message": "Task deleted successfully", "id": task_id}


@router.get("/status/{status}", response_model=List[Task])
async def get_tasks_by_status(status: str, request: Request):
    """Get tasks by status (todo, inprogress, blocked, completed)"""
    db = request.state.db
    tasks = await db.tasks.find({"status": status}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for task in tasks:
        if isinstance(task.get('created_at'), str):
            task['created_at'] = datetime.fromisoformat(task['created_at'])
        if isinstance(task.get('updated_at'), str):
            task['updated_at'] = datetime.fromisoformat(task['updated_at'])
    
    return tasks

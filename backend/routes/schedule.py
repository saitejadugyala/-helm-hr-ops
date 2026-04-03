from fastapi import APIRouter, HTTPException, Request
from typing import List
from datetime import datetime

from models.schedule import ScheduleEvent, ScheduleEventCreate, ScheduleEventUpdate

router = APIRouter(prefix="/schedule", tags=["schedule"])


@router.post("/", response_model=ScheduleEvent)
async def create_schedule_event(event: ScheduleEventCreate, request: Request):
    """Create a new schedule event"""
    db = request.state.db
    event_obj = ScheduleEvent(**event.model_dump())
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = event_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    
    await db.schedule_events.insert_one(doc)
    return event_obj


@router.get("/", response_model=List[ScheduleEvent])
async def get_schedule_events(request: Request):
    """Get all schedule events"""
    db = request.state.db
    events = await db.schedule_events.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for event in events:
        if isinstance(event.get('created_at'), str):
            event['created_at'] = datetime.fromisoformat(event['created_at'])
        if isinstance(event.get('updated_at'), str):
            event['updated_at'] = datetime.fromisoformat(event['updated_at'])
    
    return events


@router.get("/{event_id}", response_model=ScheduleEvent)
async def get_schedule_event(event_id: str, request: Request):
    """Get a specific schedule event by ID"""
    db = request.state.db
    event = await db.schedule_events.find_one({"id": event_id}, {"_id": 0})
    
    if not event:
        raise HTTPException(status_code=404, detail="Schedule event not found")
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(event.get('created_at'), str):
        event['created_at'] = datetime.fromisoformat(event['created_at'])
    if isinstance(event.get('updated_at'), str):
        event['updated_at'] = datetime.fromisoformat(event['updated_at'])
    
    return event


@router.put("/{event_id}", response_model=ScheduleEvent)
async def update_schedule_event(event_id: str, event_update: ScheduleEventUpdate, request: Request):
    """Update a schedule event"""
    db = request.state.db
    # Get existing event
    existing_event = await db.schedule_events.find_one({"id": event_id}, {"_id": 0})
    if not existing_event:
        raise HTTPException(status_code=404, detail="Schedule event not found")
    
    # Update only provided fields
    update_data = event_update.model_dump(exclude_unset=True)
    update_data['updated_at'] = datetime.now().isoformat()
    
    await db.schedule_events.update_one(
        {"id": event_id},
        {"$set": update_data}
    )
    
    # Get updated event
    updated_event = await db.schedule_events.find_one({"id": event_id}, {"_id": 0})
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(updated_event.get('created_at'), str):
        updated_event['created_at'] = datetime.fromisoformat(updated_event['created_at'])
    if isinstance(updated_event.get('updated_at'), str):
        updated_event['updated_at'] = datetime.fromisoformat(updated_event['updated_at'])
    
    return updated_event


@router.delete("/{event_id}")
async def delete_schedule_event(event_id: str, request: Request):
    """Delete a schedule event"""
    db = request.state.db
    result = await db.schedule_events.delete_one({"id": event_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Schedule event not found")
    
    return {"message": "Schedule event deleted successfully", "id": event_id}


@router.get("/day/{day}", response_model=List[ScheduleEvent])
async def get_events_by_day(day: str, request: Request):
    """Get schedule events for a specific day"""
    db = request.state.db
    events = await db.schedule_events.find({"day": day}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for event in events:
        if isinstance(event.get('created_at'), str):
            event['created_at'] = datetime.fromisoformat(event['created_at'])
        if isinstance(event.get('updated_at'), str):
            event['updated_at'] = datetime.fromisoformat(event['updated_at'])
    
    return events

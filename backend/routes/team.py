from fastapi import APIRouter, HTTPException, Request
from typing import List
from datetime import datetime

from models.team_member import TeamMember, TeamMemberCreate, TeamMemberUpdate

router = APIRouter(prefix="/team", tags=["team"])


@router.post("/", response_model=TeamMember)
async def create_team_member(member: TeamMemberCreate, request: Request):
    """Create a new team member"""
    db = request.state.db
    member_obj = TeamMember(**member.model_dump())
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = member_obj.model_dump()
    doc['created_at'] = doc['created_at'].isoformat()
    doc['updated_at'] = doc['updated_at'].isoformat()
    
    await db.team_members.insert_one(doc)
    return member_obj


@router.get("/", response_model=List[TeamMember])
async def get_team_members(request: Request):
    """Get all team members"""
    db = request.state.db
    members = await db.team_members.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for member in members:
        if isinstance(member.get('created_at'), str):
            member['created_at'] = datetime.fromisoformat(member['created_at'])
        if isinstance(member.get('updated_at'), str):
            member['updated_at'] = datetime.fromisoformat(member['updated_at'])
    
    return members


@router.get("/{member_id}", response_model=TeamMember)
async def get_team_member(member_id: str, request: Request):
    """Get a specific team member by ID"""
    db = request.state.db
    member = await db.team_members.find_one({"id": member_id}, {"_id": 0})
    
    if not member:
        raise HTTPException(status_code=404, detail="Team member not found")
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(member.get('created_at'), str):
        member['created_at'] = datetime.fromisoformat(member['created_at'])
    if isinstance(member.get('updated_at'), str):
        member['updated_at'] = datetime.fromisoformat(member['updated_at'])
    
    return member


@router.put("/{member_id}", response_model=TeamMember)
async def update_team_member(member_id: str, member_update: TeamMemberUpdate, request: Request):
    """Update a team member"""
    db = request.state.db
    # Get existing member
    existing_member = await db.team_members.find_one({"id": member_id}, {"_id": 0})
    if not existing_member:
        raise HTTPException(status_code=404, detail="Team member not found")
    
    # Update only provided fields
    update_data = member_update.model_dump(exclude_unset=True)
    update_data['updated_at'] = datetime.now().isoformat()
    
    await db.team_members.update_one(
        {"id": member_id},
        {"$set": update_data}
    )
    
    # Get updated member
    updated_member = await db.team_members.find_one({"id": member_id}, {"_id": 0})
    
    # Convert ISO string timestamps back to datetime objects
    if isinstance(updated_member.get('created_at'), str):
        updated_member['created_at'] = datetime.fromisoformat(updated_member['created_at'])
    if isinstance(updated_member.get('updated_at'), str):
        updated_member['updated_at'] = datetime.fromisoformat(updated_member['updated_at'])
    
    return updated_member


@router.delete("/{member_id}")
async def delete_team_member(member_id: str, request: Request):
    """Delete a team member"""
    db = request.state.db
    result = await db.team_members.delete_one({"id": member_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Team member not found")
    
    return {"message": "Team member deleted successfully", "id": member_id}


@router.get("/department/{department}", response_model=List[TeamMember])
async def get_team_by_department(department: str, request: Request):
    """Get team members by department"""
    db = request.state.db
    members = await db.team_members.find({"department": department}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for member in members:
        if isinstance(member.get('created_at'), str):
            member['created_at'] = datetime.fromisoformat(member['created_at'])
        if isinstance(member.get('updated_at'), str):
            member['updated_at'] = datetime.fromisoformat(member['updated_at'])
    
    return members

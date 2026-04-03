from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone
import uuid


class TeamMemberBase(BaseModel):
    name: str
    initials: str
    role: str
    department: str
    email: str
    phone: str
    status: str = "active"  # active, inactive, on_leave
    skills: List[str] = []
    availability: str = "Available"  # Available, Busy, Off
    weekly_capacity: int = 40  # hours per week
    current_workload: int = 0  # current hours assigned this week


class TeamMemberCreate(TeamMemberBase):
    pass


class TeamMember(TeamMemberBase):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class TeamMemberUpdate(BaseModel):
    name: Optional[str] = None
    initials: Optional[str] = None
    role: Optional[str] = None
    department: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None
    skills: Optional[List[str]] = None
    availability: Optional[str] = None
    weekly_capacity: Optional[int] = None
    current_workload: Optional[int] = None

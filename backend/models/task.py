from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone
import uuid


class TaskBase(BaseModel):
    title: str
    status: str = "todo"  # todo, inprogress, blocked, completed
    priority: str = "medium"  # low, medium, high
    department: str
    assignees: List[str] = []
    assignee_names: List[str] = []
    due_date: str
    due_date_full: str
    description: Optional[str] = ""
    estimated_hours: Optional[int] = 0
    skills: List[str] = []
    created_by: Optional[str] = ""
    created_date: Optional[str] = ""


class TaskCreate(TaskBase):
    pass


class Task(TaskBase):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    department: Optional[str] = None
    assignees: Optional[List[str]] = None
    assignee_names: Optional[List[str]] = None
    due_date: Optional[str] = None
    due_date_full: Optional[str] = None
    description: Optional[str] = None
    estimated_hours: Optional[int] = None
    skills: Optional[List[str]] = None

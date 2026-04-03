from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime, timezone
import uuid


class ScheduleEventBase(BaseModel):
    day: str
    time: str
    duration: int  # hours
    title: str
    assignee: str
    type: str = "task"  # task, meeting, leave


class ScheduleEventCreate(ScheduleEventBase):
    pass


class ScheduleEvent(ScheduleEventBase):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ScheduleEventUpdate(BaseModel):
    day: Optional[str] = None
    time: Optional[str] = None
    duration: Optional[int] = None
    title: Optional[str] = None
    assignee: Optional[str] = None
    type: Optional[str] = None

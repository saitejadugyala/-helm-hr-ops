from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime, timezone


class KPIData(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    open_tasks: int
    open_tasks_delta: str
    fill_rate: float
    fill_rate_delta: str
    utilization: float
    utilization_delta: str
    conflicts: int
    conflicts_delta: str
    calculated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

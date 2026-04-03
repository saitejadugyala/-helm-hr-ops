from fastapi import APIRouter, Request
from datetime import datetime, timezone

from models.kpi import KPIData

router = APIRouter(prefix="/kpis", tags=["kpis"])


@router.get("/", response_model=KPIData)
async def get_kpis(request: Request):
    """Calculate and return current KPIs"""
    db = request.state.db
    
    # Get all tasks
    all_tasks = await db.tasks.find({}, {"_id": 0}).to_list(1000)
    
    # Calculate open tasks
    open_tasks = len([t for t in all_tasks if t.get('status') in ['todo', 'inprogress', 'blocked']])
    
    # Get all team members
    team_members = await db.team_members.find({}, {"_id": 0}).to_list(1000)
    active_members = [m for m in team_members if m.get('status') == 'active']
    
    # Calculate fill rate (percentage of tasks with assignees)
    tasks_with_assignees = len([t for t in all_tasks if t.get('assignees') and len(t.get('assignees', [])) > 0])
    fill_rate = (tasks_with_assignees / len(all_tasks) * 100) if all_tasks else 0
    
    # Calculate utilization (average workload / capacity)
    total_workload = sum([m.get('current_workload', 0) for m in active_members])
    total_capacity = sum([m.get('weekly_capacity', 40) for m in active_members])
    utilization = (total_workload / total_capacity * 100) if total_capacity > 0 else 0
    
    # Calculate conflicts (simplified: members with workload > capacity)
    conflicts = len([m for m in active_members if m.get('current_workload', 0) > m.get('weekly_capacity', 40)])
    
    # For deltas, we'll use simple placeholders (in production, compare with previous period)
    kpi_data = KPIData(
        open_tasks=open_tasks,
        open_tasks_delta="+12%",
        fill_rate=round(fill_rate, 1),
        fill_rate_delta="+3%",
        utilization=round(utilization, 1),
        utilization_delta="-2%",
        conflicts=conflicts,
        conflicts_delta="+1",
        calculated_at=datetime.now(timezone.utc)
    )
    
    return kpi_data

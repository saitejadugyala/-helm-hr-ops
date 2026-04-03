from fastapi import APIRouter, Request
from datetime import datetime, timezone

from utils.business_logic import recalculate_all_workloads, detect_schedule_conflicts

router = APIRouter(prefix="/utils", tags=["utils"])


@router.post("/recalculate-workloads")
async def recalculate_workloads(request: Request):
    """Recalculate workload for all team members based on current tasks"""
    db = request.state.db
    
    await recalculate_all_workloads(db)
    
    return {
        "message": "Workloads recalculated successfully",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@router.get("/conflicts")
async def get_conflicts(request: Request):
    """Get all scheduling conflicts"""
    db = request.state.db
    
    # Get all schedule events
    events = await db.schedule_events.find({}, {"_id": 0}).to_list(1000)
    
    # Detect conflicts
    conflicts = detect_schedule_conflicts(events)
    
    return {
        "conflicts": conflicts,
        "count": len(conflicts),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

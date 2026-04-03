"""
Business logic utilities for workload calculation and conflict detection
"""
from typing import List, Dict, Tuple
from datetime import datetime, time


def calculate_workload(tasks: List[Dict], team_member_initials: str) -> int:
    """
    Calculate total workload hours for a team member based on assigned tasks
    
    Args:
        tasks: List of task dictionaries
        team_member_initials: Team member initials (e.g., 'JK')
    
    Returns:
        Total hours assigned to the team member
    """
    total_hours = 0
    for task in tasks:
        if team_member_initials in task.get('assignees', []):
            # Only count tasks that are not completed
            if task.get('status') not in ['completed']:
                total_hours += task.get('estimated_hours', 0)
    
    return total_hours


def update_team_member_workload(db, team_member_id: str, new_workload: int):
    """
    Update team member's current workload
    
    Args:
        db: Database instance
        team_member_id: Team member ID
        new_workload: New workload value in hours
    """
    return db.team_members.update_one(
        {"id": team_member_id},
        {"$set": {"current_workload": new_workload, "updated_at": datetime.now().isoformat()}}
    )


async def recalculate_all_workloads(db):
    """
    Recalculate workload for all team members based on current task assignments
    
    Args:
        db: Database instance
    """
    # Get all tasks
    all_tasks = await db.tasks.find({}, {"_id": 0}).to_list(1000)
    
    # Get all team members
    team_members = await db.team_members.find({}, {"_id": 0}).to_list(1000)
    
    # Calculate workload for each team member
    for member in team_members:
        initials = member.get('initials')
        workload = calculate_workload(all_tasks, initials)
        
        # Update in database
        await db.team_members.update_one(
            {"id": member['id']},
            {"$set": {
                "current_workload": workload,
                "updated_at": datetime.now().isoformat()
            }}
        )
        
        # Update availability based on workload
        capacity = member.get('weekly_capacity', 40)
        if workload >= capacity:
            availability = "Busy"
        elif workload > capacity * 0.8:  # 80% capacity
            availability = "Busy"
        else:
            availability = "Available"
        
        await db.team_members.update_one(
            {"id": member['id']},
            {"$set": {"availability": availability}}
        )


def detect_schedule_conflicts(events: List[Dict]) -> List[Dict]:
    """
    Detect scheduling conflicts:
    1. Overlapping events for the same person
    2. Team members scheduled for more than 8 hours in a day
    
    Args:
        events: List of schedule event dictionaries
    
    Returns:
        List of conflict dictionaries with details
    """
    conflicts = []
    
    # Group events by day and assignee
    events_by_assignee_day = {}
    for event in events:
        assignee = event.get('assignee', '')
        day = event.get('day', '')
        
        if assignee != 'All' and assignee != 'Unassigned':
            key = f"{assignee}_{day}"
            if key not in events_by_assignee_day:
                events_by_assignee_day[key] = []
            events_by_assignee_day[key].append(event)
    
    # Check for conflicts in each day for each assignee
    for key, day_events in events_by_assignee_day.items():
        assignee, day = key.split('_', 1)
        
        # Check 1: Total hours > 8 (overtime)
        total_hours = sum(e.get('duration', 0) for e in day_events)
        if total_hours > 8:
            conflicts.append({
                "type": "overtime",
                "severity": "warning",
                "assignee": assignee,
                "day": day,
                "message": f"{assignee} scheduled for {total_hours} hours on {day} (overtime)",
                "total_hours": total_hours
            })
        
        # Check 2: Overlapping time slots
        for i, event1 in enumerate(day_events):
            for event2 in day_events[i+1:]:
                if do_events_overlap(event1, event2):
                    conflicts.append({
                        "type": "overlap",
                        "severity": "danger",
                        "assignee": assignee,
                        "day": day,
                        "message": f"{assignee} has conflicting events on {day}: '{event1.get('title')}' and '{event2.get('title')}'",
                        "event1": event1.get('title'),
                        "event2": event2.get('title'),
                        "time": f"{event1.get('time')} - {event2.get('time')}"
                    })
    
    return conflicts


def do_events_overlap(event1: Dict, event2: Dict) -> bool:
    """
    Check if two events overlap in time
    
    Args:
        event1: First event dictionary with 'time' and 'duration'
        event2: Second event dictionary with 'time' and 'duration'
    
    Returns:
        True if events overlap, False otherwise
    """
    try:
        # Parse start times (format: "HH:MM")
        time1_parts = event1.get('time', '00:00').split(':')
        time2_parts = event2.get('time', '00:00').split(':')
        
        start1_hour = int(time1_parts[0])
        start1_min = int(time1_parts[1]) if len(time1_parts) > 1 else 0
        
        start2_hour = int(time2_parts[0])
        start2_min = int(time2_parts[1]) if len(time2_parts) > 1 else 0
        
        # Convert to minutes since midnight
        start1 = start1_hour * 60 + start1_min
        start2 = start2_hour * 60 + start2_min
        
        # Calculate end times
        duration1 = event1.get('duration', 1) * 60  # convert hours to minutes
        duration2 = event2.get('duration', 1) * 60
        
        end1 = start1 + duration1
        end2 = start2 + duration2
        
        # Check for overlap
        return (start1 < end2 and end1 > start2)
    
    except (ValueError, IndexError):
        return False


async def get_team_member_conflicts(db, team_member_initials: str) -> List[str]:
    """
    Get list of conflict messages for a specific team member
    
    Args:
        db: Database instance
        team_member_initials: Team member initials
    
    Returns:
        List of conflict message strings
    """
    # Get all schedule events
    events = await db.schedule_events.find({}, {"_id": 0}).to_list(1000)
    
    # Detect all conflicts
    all_conflicts = detect_schedule_conflicts(events)
    
    # Filter conflicts for this team member
    member_conflicts = [
        c['message'] for c in all_conflicts 
        if c.get('assignee') == team_member_initials
    ]
    
    return member_conflicts


def validate_task_assignment(team_member: Dict, task: Dict) -> Tuple[bool, str]:
    """
    Validate if a task can be assigned to a team member
    
    Args:
        team_member: Team member dictionary
        task: Task dictionary
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check if member is active
    if team_member.get('status') != 'active':
        return False, f"{team_member.get('name')} is not active"
    
    # Check workload capacity
    current_workload = team_member.get('current_workload', 0)
    capacity = team_member.get('weekly_capacity', 40)
    estimated_hours = task.get('estimated_hours', 0)
    
    if current_workload + estimated_hours > capacity:
        hours_over = current_workload + estimated_hours - capacity
        return False, f"This would exceed {team_member.get('name')}'s capacity by {hours_over} hours"
    
    # Check department match (warning, not blocking)
    if team_member.get('department') != task.get('department'):
        # This is just a warning, still valid
        pass
    
    return True, ""

"""
Seed script to populate initial data in the database
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timezone
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]


async def seed_data():
    """Seed the database with initial data"""
    
    # Clear existing data
    await db.tasks.delete_many({})
    await db.team_members.delete_many({})
    await db.schedule_events.delete_many({})
    
    print("Cleared existing data...")
    
    # Seed team members
    team_members = [
        {
            "id": "member-1",
            "name": "Avery Chen",
            "initials": "AC",
            "role": "Sales Manager",
            "department": "Sales",
            "email": "avery.chen@company.com",
            "phone": "+1 (555) 123-4567",
            "status": "active",
            "skills": ["Onboarding", "Client Relations", "CRM"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 8,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-2",
            "name": "Sarah Mitchell",
            "initials": "SM",
            "role": "HR Specialist",
            "department": "HR",
            "email": "sarah.mitchell@company.com",
            "phone": "+1 (555) 234-5678",
            "status": "active",
            "skills": ["Employee Relations", "Recruitment", "Policy"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 12,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-3",
            "name": "John Kim",
            "initials": "JK",
            "role": "Senior Developer",
            "department": "IT",
            "email": "john.kim@company.com",
            "phone": "+1 (555) 345-6789",
            "status": "active",
            "skills": ["System Architecture", "Database", "Migration"],
            "availability": "Busy",
            "weekly_capacity": 40,
            "current_workload": 38,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-4",
            "name": "Lisa Martinez",
            "initials": "LM",
            "role": "DevOps Engineer",
            "department": "IT",
            "email": "lisa.martinez@company.com",
            "phone": "+1 (555) 456-7890",
            "status": "active",
            "skills": ["Cloud Infrastructure", "CI/CD", "Monitoring"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 20,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-5",
            "name": "Alex Davis",
            "initials": "AD",
            "role": "Financial Analyst",
            "department": "Finance",
            "email": "alex.davis@company.com",
            "phone": "+1 (555) 567-8901",
            "status": "active",
            "skills": ["Financial Analysis", "Excel", "Payroll Systems"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 24,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-6",
            "name": "Maria Brown",
            "initials": "MB",
            "role": "Accountant",
            "department": "Finance",
            "email": "maria.brown@company.com",
            "phone": "+1 (555) 678-9012",
            "status": "active",
            "skills": ["Accounting", "Bookkeeping", "Financial Reporting"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 18,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-7",
            "name": "Paul Quinn",
            "initials": "PQ",
            "role": "Software Engineer",
            "department": "IT",
            "email": "paul.quinn@company.com",
            "phone": "+1 (555) 789-0123",
            "status": "active",
            "skills": ["Full Stack Development", "API Design", "Testing"],
            "availability": "Available",
            "weekly_capacity": 40,
            "current_workload": 32,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "member-8",
            "name": "John Doe",
            "initials": "JD",
            "role": "Finance Manager",
            "department": "Finance",
            "email": "john.doe@company.com",
            "phone": "+1 (555) 890-1234",
            "status": "active",
            "skills": ["Budget Planning", "Financial Strategy", "Analysis"],
            "availability": "Busy",
            "weekly_capacity": 40,
            "current_workload": 42,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    await db.team_members.insert_many(team_members)
    print(f"Seeded {len(team_members)} team members...")
    
    # Seed tasks
    tasks = [
        {
            "id": "task-1",
            "title": "Prepare payroll variance report",
            "status": "todo",
            "priority": "high",
            "department": "Finance",
            "assignees": ["AD", "MB"],
            "assignee_names": ["Alex Davis", "Maria Brown"],
            "due_date": "Thu",
            "due_date_full": "January 16, 2025",
            "description": "Analyze payroll discrepancies between forecasted and actual costs for Q4. Include breakdown by department and employee category.",
            "estimated_hours": 8,
            "skills": ["Financial Analysis", "Excel", "Payroll Systems"],
            "created_by": "Sarah Mitchell",
            "created_date": "Jan 10, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "task-2",
            "title": "Client onboarding session",
            "status": "todo",
            "priority": "medium",
            "department": "Sales",
            "assignees": ["AC"],
            "assignee_names": ["Avery Chen"],
            "due_date": "Tue",
            "due_date_full": "January 14, 2025",
            "description": "Conduct comprehensive onboarding session for new enterprise client. Cover product features, implementation timeline, and support resources.",
            "estimated_hours": 4,
            "skills": ["Client Relations", "Product Knowledge", "Presentation"],
            "created_by": "John Kim",
            "created_date": "Jan 8, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "task-3",
            "title": "System migration phase 2",
            "status": "inprogress",
            "priority": "high",
            "department": "IT",
            "assignees": ["JK", "LM", "PQ"],
            "assignee_names": ["John Kim", "Lisa Martinez", "Paul Quinn"],
            "due_date": "Fri",
            "due_date_full": "January 17, 2025",
            "description": "Complete database migration to new infrastructure. Test data integrity and backup procedures. Coordinate with DevOps for deployment.",
            "estimated_hours": 20,
            "skills": ["Database Migration", "System Architecture", "DevOps"],
            "created_by": "Sarah Mitchell",
            "created_date": "Jan 5, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "task-4",
            "title": "Employee satisfaction survey",
            "status": "inprogress",
            "priority": "low",
            "department": "HR",
            "assignees": ["SM"],
            "assignee_names": ["Sarah Mitchell"],
            "due_date": "Mon",
            "due_date_full": "January 20, 2025",
            "description": "Design and distribute quarterly employee satisfaction survey. Analyze responses and prepare summary report for leadership team.",
            "estimated_hours": 12,
            "skills": ["Survey Design", "Data Analysis", "HR Policy"],
            "created_by": "Alex Davis",
            "created_date": "Jan 6, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "task-5",
            "title": "Q4 budget review meeting",
            "status": "blocked",
            "priority": "high",
            "department": "Finance",
            "assignees": ["JD"],
            "assignee_names": ["John Doe"],
            "due_date": "Wed",
            "due_date_full": "January 15, 2025",
            "description": "Review Q4 budget performance with department heads. Identify variances and plan corrective actions for Q1.",
            "estimated_hours": 6,
            "skills": ["Budget Planning", "Financial Analysis", "Leadership"],
            "created_by": "Maria Brown",
            "created_date": "Jan 9, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "task-6",
            "title": "Update HR policy documentation",
            "status": "todo",
            "priority": "low",
            "department": "HR",
            "assignees": [],
            "assignee_names": [],
            "due_date": "Mon",
            "due_date_full": "January 22, 2025",
            "description": "Review and update company HR policies to reflect recent labor law changes. Ensure compliance with new regulations.",
            "estimated_hours": 6,
            "skills": ["HR Policy", "Legal Compliance", "Documentation"],
            "created_by": "Sarah Mitchell",
            "created_date": "Jan 11, 2025",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    await db.tasks.insert_many(tasks)
    print(f"Seeded {len(tasks)} tasks...")
    
    # Seed schedule events
    schedule_events = [
        {
            "id": "event-1",
            "day": "Monday",
            "time": "09:00",
            "duration": 2,
            "title": "Team Standup",
            "assignee": "All",
            "type": "meeting",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "event-2",
            "day": "Tuesday",
            "time": "10:00",
            "duration": 4,
            "title": "Client Onboarding - AC",
            "assignee": "Avery Chen",
            "type": "task",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "event-3",
            "day": "Wednesday",
            "time": "14:00",
            "duration": 3,
            "title": "Budget Review",
            "assignee": "John Doe",
            "type": "meeting",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "event-4",
            "day": "Thursday",
            "time": "09:00",
            "duration": 6,
            "title": "Payroll Prep - AD/MB",
            "assignee": "Multiple",
            "type": "task",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        },
        {
            "id": "event-5",
            "day": "Friday",
            "time": "11:00",
            "duration": 4,
            "title": "System Migration",
            "assignee": "John Kim",
            "type": "task",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
    ]
    
    await db.schedule_events.insert_many(schedule_events)
    print(f"Seeded {len(schedule_events)} schedule events...")
    
    print("\n✅ Database seeding completed successfully!")
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_data())

# Helm HR Ops

**Direct. Assign. Adapt.**

A manager-facing HR operations dashboard that streamlines task distribution, team scheduling, and workload optimization for mid-to-large organizations. Built with React, FastAPI, and MongoDB.

---

## [38;5;39m[22m[1m[0mOverview

Helm HR Ops helps people managers, HR operations leads, and shift supervisors to:
- **Distribute tasks** quickly and transparently
- **Assign work** to the right people based on availability and skills
- **Manage schedules** and resolve conflicts proactively
- **Optimize workload** across teams with real-time capacity tracking

---

## [38;5;39m[22m[1m[0mFeatures

### [38;5;39m[22m[1m[0m[38;5;45mDashboard & KPIs[0m
- **Real-time metrics**: Open tasks, fill rate, utilization, conflicts
- **Live calculations** from database (not hardcoded)
- **Trend indicators** showing changes from previous period

### [38;5;39m[22m[1m[0m[38;5;45mTask Management[0m
- **Kanban board** with drag-and-drop (To Do, In Progress, Blocked)
- **Task CRUD** operations with full details
- **Skill-based** assignment
- **Priority levels** and due date tracking
- **Multi-assignee** support

### [38;5;39m[22m[1m[0m[38;5;45mSchedule Management[0m
- **Weekly calendar** view with drag-and-drop
- **Conflict detection** for overlapping meetings and overtime
- **Time slot** management (8 AM - 8 PM)
- **Event types**: Tasks, Meetings, Leave

### [38;5;39m[22m[1m[0m[38;5;45mTeam Management[0m
- **Team member** profiles with skills and availability
- **Workload tracking** (current hours vs. capacity)
- **Department-based** organization
- **Grid and list** view modes

### [38;5;39m[22m[1m[0m[38;5;45m🤖 AI Recommendations (UI Ready)[0m
- Expandable recommendation cards
- Before/after comparison metrics
- Impact analysis and reasoning
- Ready for LLM integration

### [38;5;39m[22m[1m[0m[38;5;45mBookmark Management[0m
- Integration of Bookmark CRUD APIs
- User-specific bookmarks for quick access
- Validation and error handling utilities
- Consistent RESTful endpoint design

---

## [38;5;39m[22m[1m[0mArchitecture

```

  React Frontend   (Port 3000)
  + Tailwind CSS 
  + Shadcn UI    

         
          REST API
         

  FastAPI Backend  (Port 8001)
  + Pydantic     

         
          Motor
         

    MongoDB        (Port 27017)
   Database      

```

---

## [38;5;39m[22m[1m[0mGetting Started

### Prerequisites
- Node.js 18+ and Yarn
- Python 3.11+
- MongoDB (running locally or via connection string)

### Installation

#### 1. Clone and Install Dependencies

```bash
# Install backend dependencies
cd /app/backend
pip install -r requirements.txt

# Install frontend dependencies
cd /app/frontend
yarn install
```

#### 2. Configure Environment Variables

**Backend** (`/app/backend/.env`):
```env
MONGO_URL=mongodb://localhost:27017/
DB_NAME=helm_hr_ops
CORS_ORIGINS=*
```

**Frontend** (`/app/frontend/.env`):
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

#### 3. Seed the Database

```bash
cd /app/backend
python seed.py
```

This will create:
- 8 team members across Finance, HR, IT, Sales departments
- 6 tasks with various statuses and priorities
- 5 schedule events for the week

#### 4. Start the Application

**Backend**:
```bash
cd /app/backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload
```

**Frontend**:
```bash
cd /app/frontend
yarn start
```

Access the app at: `http://localhost:3000`

---

## [38;5;39m[22m[1m[0mProject Structure

```
/app
├── backend/
│   ├── models/              # Pydantic models
│   │   ├── task.py
│   │   ├── team_member.py
│   │   ├── schedule.py
│   │   ├── bookmark.py      # New Bookmark model
│   │   └── kpi.py
│   ├── routes/              # API endpoints
│   │   ├── tasks.py
│   │   ├── team.py
│   │   ├── schedule.py
│   │   ├── bookmarks.py     # New Bookmark CRUD routes
│   │   └── kpis.py
│   ├── server.py            # FastAPI app
│   ├── seed.py              # Database seeding script
│   ├── utils/               # Utility functions
│   │   ├── validation.py    # Central validation
│   │   └── error_handling.py
│   └── requirements.txt     # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   │   ├── ui/          # Shadcn UI components
│   │   │   ├── KanbanBoard.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── TopBar.jsx
│   │   ├── pages/           # Page components
│   │   │   ├── Overview.jsx
│   │   │   ├── Tasks.jsx
│   │   │   ├── Schedule.jsx
│   │   │   ├── Team.jsx
│   │   │   ├── Bookmarks.jsx # Frontend page for bookmarks
│   │   │   ├── Reports.jsx
│   │   │   └── Settings.jsx
│   │   ├── services/        # API service layer
│   │   │   └── api.js
│   │   └── App.jsx
│   └── package.json
│
└── memory/
    └── test_credentials.md  # Test login credentials
```

---

## [38;5;39m[22m[1m[0mAuthentication

Currently using **localStorage-based authentication** for demo purposes.

### Demo Credentials
- **Email**: demo@helmhr.com
- **Password**: demo123

Or sign up with any email (minimum 6 character password).

> **Note**: Authentication is frontend-only. For production, implement JWT-based backend authentication.

---

## [38;5;39m[22m[1m[0mAPI Endpoints

### Base URL
```
http://localhost:8001/api
```

### Tasks
- `GET /api/tasks/` - Get all tasks
- `POST /api/tasks/` - Create new task
- `GET /api/tasks/{task_id}` - Get task by ID
- `PUT /api/tasks/{task_id}` - Update task
- `DELETE /api/tasks/{task_id}` - Delete task
- `GET /api/tasks/status/{status}` - Filter by status

### Team Members
- `GET /api/team/` - Get all team members
- `POST /api/team/` - Create new team member
- `GET /api/team/{member_id}` - Get member by ID
- `PUT /api/team/{member_id}` - Update member
- `DELETE /api/team/{member_id}` - Delete member
- `GET /api/team/department/{department}` - Filter by department

### Schedule
- `GET /api/schedule/` - Get all events
- `POST /api/schedule/` - Create new event
- `GET /api/schedule/{event_id}` - Get event by ID
- `PUT /api/schedule/{event_id}` - Update event
- `DELETE /api/schedule/{event_id}` - Delete event
- `GET /api/schedule/day/{day}` - Filter by day

### KPIs
- `GET /api/kpis/` - Get calculated KPIs

### Bookmarks
- `GET /api/bookmarks/` - Get all bookmarks for user
- `POST /api/bookmarks/` - Create new bookmark
- `GET /api/bookmarks/{bookmark_id}` - Get bookmark by ID
- `PUT /api/bookmarks/{bookmark_id}` - Update bookmark
- `DELETE /api/bookmarks/{bookmark_id}` - Delete bookmark

### Example API Call

```bash
# Get all tasks
curl -X GET http://localhost:8001/api/tasks/

# Create a task
curl -X POST http://localhost:8001/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Task",
    "status": "todo",
    "priority": "high",
    "department": "IT",
    "assignees": ["JK"],
    "assignee_names": ["John Kim"],
    "due_date": "Mon",
    "due_date_full": "January 27, 2025"
  }'

# Example Bookmark Operations

# Create a bookmark
curl -X POST http://localhost:8001/api/bookmarks/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user-123",
    "title": "Important Task",
    "url": "/tasks/task-1"
  }'

# Get all bookmarks for the user
curl -X GET http://localhost:8001/api/bookmarks/?user_id=user-123
```

---

## [38;5;39m[22m[1m[0mTech Stack

### Frontend
- **React 18** - UI library
- **React Router 6** - Navigation
- **Tailwind CSS** - Styling
- **Shadcn UI** - Component library
- **Framer Motion** - Animations
- **Axios** - HTTP client

### Backend
- **FastAPI** - Web framework
- **Pydantic** - Data validation
- **Motor** - Async MongoDB driver
- **Python 3.11** - Runtime

### Database
- **MongoDB** - NoSQL database

### Dev Tools
- **Craco** - Create React App configuration
- **ESLint** - Linting
- **Hot Reload** - Development

---

## [38;5;39m[22m[1m[0mData Models

### Task
```python
{
  "id": "task-1",
  "title": "Prepare payroll report",
  "status": "todo",  # todo, inprogress, blocked, completed
  "priority": "high",  # low, medium, high
  "department": "Finance",
  "assignees": ["AD", "MB"],
  "assignee_names": ["Alex Davis", "Maria Brown"],
  "due_date": "Thu",
  "due_date_full": "January 16, 2025",
  "description": "...",
  "estimated_hours": 8,
  "skills": ["Financial Analysis", "Excel"],
  "created_by": "Sarah Mitchell",
  "created_date": "Jan 10, 2025"
}
```

### Team Member
```python
{
  "id": "member-1",
  "name": "Avery Chen",
  "initials": "AC",
  "role": "Sales Manager",
  "department": "Sales",
  "email": "avery.chen@company.com",
  "phone": "+1 (555) 123-4567",
  "status": "active",
  "skills": ["Onboarding", "Client Relations"],
  "availability": "Available",
  "weekly_capacity": 40,
  "current_workload": 8
}
```

### Schedule Event
```python
{
  "id": "event-1",
  "day": "Monday",
  "time": "09:00",
  "duration": 2,  # hours
  "title": "Team Standup",
  "assignee": "All",
  "type": "meeting"  # task, meeting, leave
}
```

### Bookmark
```python
{
  "id": "bookmark-1",
  "user_id": "user-123",
  "title": "Important Task",
  "url": "/tasks/task-1",
  "tags": ["urgent", "finance"],
  "created_date": "Feb 10, 2025"
}
```

Bookmarks store user-specific links for quick access to tasks, schedules, or reports. Tags allow categorizing bookmarks for filtering.

---

## [38;5;39m[22m[1m[0mTesting

### Backend API Testing

```bash
# Test KPIs endpoint
curl http://localhost:8001/api/kpis/

# Test tasks endpoint
curl http://localhost:8001/api/tasks/

# Test bookmarks endpoint
curl http://localhost:8001/api/bookmarks/
```

### Frontend Testing

Access the following pages:
1. **Overview** - `http://localhost:3000/`
2. **Tasks** - `http://localhost:3000/tasks`
3. **Schedule** - `http://localhost:3000/schedule`
4. **Team** - `http://localhost:3000/team`
5. **Bookmarks** - `http://localhost:3000/bookmarks`

---

## [38;5;39m[22m[1m[0mDesign System

### Colors
- **Primary**: Deep teal (#1b6d85)
- **Secondary**: Forest green (#3d6b52)
- **Success**: Green (#1f8a5b)
- **Warning**: Orange (#f5a524)
- **Danger**: Red (#e4572e)

### Typography
- **Font Family**: Work Sans
- **Base Size**: 15px
- **Heading**: Bold 600-700

### Components
Built with **Shadcn UI** - accessible, customizable components:
- Buttons, Cards, Dialogs
- Tables, Badges, Avatars
- Select, Input, Textarea

---

## [38;5;39m[22m[1m[0mRoadmap

### [1004[94m[1m Phase 1: Backend Foundation (COMPLETE) [0m
- REST API with FastAPI
- MongoDB integration
- Frontend-backend connection
- Real-time KPI calculations

### [1004[93m[1m Phase 2: Business Logic (IN PROGRESS) [0m
- Workload calculation when assigning tasks
- Conflict detection for scheduling
- Availability tracking
- Validation rules

### [1004[95m[1m Phase 3: AI Integration (PLANNED) [0m
- LLM integration (OpenAI/Claude/Gemini)
- Skill matching algorithm
- Smart assignment suggestions
- Capacity optimization

### [1004[92m[1m Phase 4: Production Ready (PLANNED) [0m
- JWT authentication
- Role-based access control
- External integrations (Calendar, HRIS)
- Real-time updates (WebSockets)
- Advanced analytics

---

## [38;5;39m[22m[1m[0mKnown Issues

1. **Authentication**: Currently frontend-only (localStorage)
2. **AI Recommendations**: UI ready but not generating (hardcoded)
3. **Schedule Events**: Not showing if week doesn't match seeded data
4. **Conflict Detection**: UI shows static conflicts

---

## [38;5;39m[22m[1m[0mContributing

### Running in Development

1. **Backend** (with auto-reload):
```bash
cd /app/backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

2. **Frontend** (with hot reload):
```bash
cd /app/frontend
yarn start
```

### Code Style
- **Python**: Follow PEP 8
- **JavaScript**: ESLint configuration included
- **Components**: Functional components with hooks

---

## [38;5;39m[22m[1m[0mEnvironment Variables

### Backend (.env)
```env
MONGO_URL=mongodb://localhost:27017/
DB_NAME=helm_hr_ops
CORS_ORIGINS=*
```

### Frontend (.env)
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

> [31m[1mNever commit .env files or hardcode credentials![0m

---

## [38;5;39m[22m[1m[0mSecurity Notes

- All API calls use environment variables
- MongoDB connections via secure URLs
- CORS configured for development
- For production: Add JWT tokens, HTTPS, rate limiting

---

## [38;5;39m[22m[1m[0mLicense

This project is for demonstration purposes.

---

## [38;5;39m[22m[1m[0mTeam & Support

Built for people managers, HR operations leads, and shift supervisors.

For questions or issues, refer to the codebase documentation in:
- `/app/FEATURE_STATUS_REPORT.md` - Feature implementation status
- `/app/design_guidelines.md` - UI/UX design specifications

---

## [38;5;39m[22m[1m[0mQuick Start Checklist

- [ ] Install dependencies (backend + frontend)
- [ ] Configure `.env` files
- [ ] Start MongoDB
- [ ] Run seed script
- [ ] Start backend server
- [ ] Start frontend dev server
- [ ] Login with demo credentials
- [ ] Explore the dashboard!

**Happy managing! [38;5;33m[1m[0m[0m🚀**

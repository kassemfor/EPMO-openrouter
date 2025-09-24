import os, textwrap, pathlib, zipfile

def write_files(root: pathlib.Path, files: dict):
    root.mkdir(parents=True, exist_ok=True)
    for path, content in files.items():
        p = root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(content).strip() + "\n", encoding="utf-8")

def zip_dir(dir_path: pathlib.Path, zip_path: pathlib.Path):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for folder, _, filenames in os.walk(dir_path):
            for filename in filenames:
                fp = pathlib.Path(folder) / filename
                z.write(fp, fp.relative_to(dir_path.parent))

# ---------------------------
# Project 1: epmo-gantt (Vite + React + Supabase + Gantt)
# ---------------------------
epmo_files = {}

epmo_files["README.md"] = """
# epmo-gantt (Vite + React + Supabase)

A minimal React/Vite app that renders a Project Schedule (Gantt) page backed by Supabase `project_tasks`, with fallback data if the table is empty.

## Prereqs
- Node.js 18+ and npm
- Supabase project with:
  - `VITE_SUPABASE_URL`
  - `VITE_SUPABASE_ANON_KEY`
- Run the SQL you already applied for `public.project_tasks`.

## Quick start
1) cp .env.example .env  # set your Supabase values
2) npm install
3) npm run dev
4) Visit:
   - /                  (Home)
   - /projects          (Paste a Project UUID and navigate)
   - /projects/<YOUR_UUID>/schedule

If no tasks are found for the given project_id, the page shows fallback sample tasks.

## Notes
- The app reads tasks from `public.project_tasks` filtered by `project_id`.
- Default RLS in the SQL allows authenticated users; enable anon read in Supabase if you need public access for quick testing.
"""

epmo_files[".env.example"] = """
VITE_SUPABASE_URL=https://YOUR-PROJECT.supabase.co
VITE_SUPABASE_ANON_KEY=YOUR-ANON-KEY
"""

epmo_files["package.json"] = """
{
  "name": "epmo-gantt",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview --port 5173"
  },
  "dependencies": {
    "@supabase/supabase-js": "^2.45.0",
    "dayjs": "^1.11.11",
    "gantt-task-react": "^0.7.15",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.26.1"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.1",
    "vite": "^5.4.7"
  }
}
"""

epmo_files["vite.config.js"] = """
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()]
});
"""

epmo_files["index.html"] = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>EPMO Gantt</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
"""

epmo_files["src/index.css"] = """
:root { --bg:#0b1020; --card:#12182a; --text:#e8edf7; --muted:#95a1c5; --accent:#4cc9f0; }
* { box-sizing: border-box; }
body { margin:0; font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial; background:var(--bg); color:var(--text); }
a { color: var(--accent); text-decoration: none; }
.header { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 16px; background:#0f1530; position:sticky; top:0; }
.container { padding: 16px; }
.card { background:var(--card); padding:16px; border-radius:10px; box-shadow:0 1px 3px rgba(0,0,0,.2); }
.input { background:#0f1530; color:var(--text); border:1px solid #2a355a; border-radius:6px; padding:8px; width:360px; }
.btn { background:var(--accent); color:#08101d; border:none; padding:8px 12px; border-radius:6px; cursor:pointer; margin-left:8px; }
label { font-size: 14px; color: var(--muted); }
select { background:#0f1530; color:var(--text); border:1px solid #2a355a; border-radius:6px; padding:8px; }
"""

epmo_files["src/main.jsx"] = """
import React from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import App from './App.jsx';
import './index.css';

const root = createRoot(document.getElementById('root'));
root.render(
  <BrowserRouter>
    <App />
  </BrowserRouter>
);
"""

epmo_files["src/App.jsx"] = """
import Routes from './Routes.jsx';

export default function App() {
  return <Routes />;
}
"""

epmo_files["src/Routes.jsx"] = """
import { Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home.jsx';
import ProjectsIndex from './pages/projects/Index.jsx';
import Schedule from './pages/projects/Schedule.jsx';

export default function AppRoutes() {
  return (
    <>
      <header className="header">
        <div><strong>EPMO Gantt</strong></div>
        <nav style={{display:'flex', gap:12}}>
          <Link to="/">Home</Link>
          <Link to="/projects">Projects</Link>
        </nav>
      </header>
      <main className="container">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/projects" element={<ProjectsIndex />} />
          <Route path="/projects/:projectId/schedule" element={<Schedule />} />
        </Routes>
      </main>
    </>
  );
}
"""

epmo_files["src/pages/Home.jsx"] = """
import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="card">
      <h2>Welcome to the EPMO Gantt Demo</h2>
      <p>
        This app renders a Gantt schedule for a given project from Supabase
        <code> public.project_tasks </code>. If no tasks are found, it shows fallback
        sample tasks.
      </p>
      <p>
        Go to <Link to="/projects">Projects</Link> to open a schedule by Project UUID.
      </p>
    </div>
  );
}
"""

epmo_files["src/pages/projects/Index.jsx"] = """
import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

export default function ProjectsIndex() {
  const [pid, setPid] = useState('');
  const nav = useNavigate();

  return (
    <div className="card">
      <h3>Open a Project Schedule</h3>
      <p>Paste a Project UUID (from your Supabase public.projects table) and open its Gantt schedule.</p>
      <div style={{display:'flex', alignItems:'center', gap:8}}>
        <input className="input" placeholder="Project UUID" value={pid} onChange={(e)=>setPid(e.target.value)} />
        <button className="btn" onClick={()=> pid && nav(`/projects/${pid}/schedule`)}>Open Schedule</button>
      </div>
      <p style={{marginTop:12, color:'#95a1c5'}}>
        Tip: If no tasks exist for the project, the page will show fallback tasks to demonstrate the Gantt.
      </p>
    </div>
  );
}
"""

epmo_files["src/pages/projects/Schedule.jsx"] = """
import { useEffect, useMemo, useState } from 'react';
import { ViewMode, Gantt } from 'gantt-task-react';
import 'gantt-task-react/dist/index.css';
import dayjs from 'dayjs';
import { getProjectTasks } from '../../services/pmoService';
import { useParams } from 'react-router-dom';

function toGanttTasks(rows) {
  return rows.map((r) => ({
    id: r.id,
    name: r.name,
    start: new Date(r.start_date),
    end: new Date(r.end_date),
    type: 'task',
    progress: Number(r.progress ?? 0),
    dependencies: r.dependencies ? r.dependencies.split(',').map(s => s.trim()) : [],
    styles: {
      backgroundColor:
        r.status === 'done' ? '#16a34a' :
        r.status === 'blocked' ? '#dc2626' :
        r.status === 'in_progress' ? '#2563eb' :
        '#6b7280',
      progressColor: '#0ea5e9',
      progressSelectedColor: '#0284c7'
    }
  }));
}

const fallback = [
  { id: 't1', name: 'Initiation', start: dayjs().subtract(10, 'day').toDate(), end: dayjs().subtract(5, 'day').toDate(), type: 'task', progress: 100 },
  { id: 't2', name: 'Planning', start: dayjs().subtract(4, 'day').toDate(), end: dayjs().add(2, 'day').toDate(), type: 'task', progress: 60, dependencies: ['t1'] },
  { id: 't3', name: 'Execution', start: dayjs().add(3, 'day').toDate(), end: dayjs().add(18, 'day').toDate(), type: 'task', progress: 10, dependencies: ['t2'] }
];

export default function Schedule() {
  const { projectId } = useParams();
  const [tasks, setTasks] = useState([]);
  const [mode, setMode] = useState(ViewMode.Week);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let mounted = true;
    async function load() {
      try {
        if (!projectId) throw new Error('Missing projectId');
        const rows = await getProjectTasks(projectId);
        if (mounted) setTasks(rows.length ? toGanttTasks(rows) : fallback);
      } catch (e) {
        console.error('Failed to load tasks', e);
        setTasks(fallback);
      } finally {
        if (mounted) setLoading(false);
      }
    }
    load();
    return () => { mounted = false; };
  }, [projectId]);

  const columnWidth = useMemo(() => {
    switch (mode) {
      case ViewMode.Day: return 60;
      case ViewMode.Week: return 200;
      case ViewMode.Month: return 300;
      default: return 200;
    }
  }, [mode]);

  if (loading) return <div className="card">Loading schedule…</div>;

  return (
    <div className="card" style={{display:'grid', gap:12}}>
      <div style={{display:'flex', alignItems:'center', gap:8}}>
        <h1 style={{margin:0, fontSize:18, flex:1}}>Project Schedule</h1>
        <label>View:</label>
        <select value={mode} onChange={(e) => setMode(e.target.value)}>
          <option value={ViewMode.Day}>Day</option>
          <option value={ViewMode.Week}>Week</option>
          <option value={ViewMode.Month}>Month</option>
        </select>
      </div>

      <div style={{ background:'#fff', color:'#000', borderRadius:8, overflow:'auto' }}>
        <Gantt
          tasks={tasks}
          viewMode={mode}
          columnWidth={columnWidth}
          listCellWidth="220px"
          barProgressColor="#38bdf8"
          onClick={(task) => console.log('Task click', task)}
          onDateChange={(task) => console.log('Date change', task)}
          onProgressChange={(task) => console.log('Progress change', task)}
        />
      </div>
    </div>
  );
}
"""

epmo_files["src/lib/supabase.js"] = """
import { createClient } from '@supabase/supabase-js';

const url = import.meta.env.VITE_SUPABASE_URL;
const anon = import.meta.env.VITE_SUPABASE_ANON_KEY;

if (!url || !anon) {
  console.warn('Supabase env values are missing. Set VITE_SUPABASE_URL and VITE_SUPABASE_ANON_KEY in .env');
}

export const supabase = createClient(url, anon);
"""

epmo_files["src/services/pmoService.js"] = """
import { supabase } from '../lib/supabase';

export async function getProjectTasks(projectId) {
  const { data, error } = await supabase
    .from('project_tasks')
    .select('*')
    .eq('project_id', projectId)
    .order('start_date', { ascending: true });

  if (error) throw error;
  return data ?? [];
}
"""

# ---------------------------
# Project 2: pmo-dash-app (Python Dash)
# ---------------------------
dash_files = {}

dash_files["README.md"] = """
# Enterprise PMO Dashboard (Dash/Plotly)

Gantt schedule using Plotly, SQLite by default with seeded project/tasks. Ready to switch to Postgres later.

## Quick start
1) Python 3.10+
2) python -m venv .venv
3) source .venv/bin/activate   (Windows: .venv\\\\Scripts\\\\activate)
4) pip install -r requirements.txt
5) cp .env.example .env
6) python -m pmo_dash.app
7) Open http://127.0.0.1:8050

## Switch to Postgres later
- Set DATABASE_URL in .env to e.g. postgresql+psycopg2://user:pass@host:5432/dbname
- pip install psycopg2-binary
"""

dash_files["requirements.txt"] = """
dash==2.17.1
plotly==5.23.0
sqlmodel==0.0.16
SQLAlchemy==2.0.32
pydantic==2.9.2
python-dotenv==1.0.1
pandas==2.2.2
"""

dash_files[".env.example"] = """
DATABASE_URL=sqlite:///./pmo.db
HOST=127.0.0.1
PORT=8050
DEBUG=true
"""

dash_files["pmo_dash/__init__.py"] = ""
dash_files["pmo_dash/config.py"] = """
import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./pmo.db")
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "8050"))
DEBUG = os.getenv("DEBUG", "true").lower() == "true"
"""

dash_files["pmo_dash/db.py"] = """
from sqlmodel import SQLModel, create_engine, Session
from .config import DATABASE_URL

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, echo=False, connect_args=connect_args)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)
"""

dash_files["pmo_dash/models.py"] = """
from typing import Optional
from datetime import date, datetime
from sqlmodel import SQLModel, Field, Relationship

class Project(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    tasks: list["Task"] = Relationship(back_populates="project")

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    project_id: int = Field(foreign_key="project.id")
    name: str
    start_date: date
    end_date: date
    progress: float = 0
    status: str = "planned"  # planned, in_progress, blocked, done
    dependencies: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    project: Optional[Project] = Relationship(back_populates="tasks")
"""

dash_files["pmo_dash/services/__init__.py"] = ""
dash_files["pmo_dash/services/tasks.py"] = """
from typing import List, Optional
from datetime import date
from sqlmodel import select
from ..db import get_session
from ..models import Task, Project

def list_projects() -> List[Project]:
    with get_session() as s:
        return s.exec(select(Project).order_by(Project.name)).all()

def list_tasks(project_id: int) -> List[Task]:
    with get_session() as s:
        return s.exec(
            select(Task).where(Task.project_id == project_id).order_by(Task.start_date)
        ).all()

def create_project(name: str, description: Optional[str] = None) -> Project:
    with get_session() as s:
        p = Project(name=name, description=description)
        s.add(p); s.commit(); s.refresh(p)
        return p

def create_task(project_id: int, name: str, start_date: date, end_date: date,
                progress: float = 0, status: str = "planned", dependencies: Optional[str] = None) -> Task:
    with get_session() as s:
        t = Task(project_id=project_id, name=name, start_date=start_date, end_date=end_date,
                 progress=progress, status=status, dependencies=dependencies)
        s.add(t); s.commit(); s.refresh(t)
        return t
"""

dash_files["pmo_dash/seed.py"] = """
from datetime import date, timedelta
from .db import get_session
from .models import Project, Task

def seed_if_empty():
    with get_session() as s:
        if s.query(Project).count():
            return
        p = Project(name="Sample Project", description="Demo data")
        s.add(p); s.commit(); s.refresh(p)

        today = date.today()
        tasks = [
            Task(project_id=p.id, name="Initiation",
                 start_date=today - timedelta(days=10), end_date=today - timedelta(days=5),
                 progress=100, status="done"),
            Task(project_id=p.id, name="Planning",
                 start_date=today - timedelta(days=4), end_date=today + timedelta(days=2),
                 progress=60, status="in_progress"),
            Task(project_id=p.id, name="Execution",
                 start_date=today + timedelta(days=3), end_date=today + timedelta(days=18),
                 progress=10, status="planned"),
        ]
        s.add_all(tasks); s.commit()
"""

dash_files["pmo_dash/pages/__init__.py"] = ""
dash_files["pmo_dash/pages/home.py"] = """
import dash
from dash import html
dash.register_page(__name__, path="/", title="Overview")
layout = html.Div([
    html.Div("Welcome to the Enterprise PMO Dashboard", className="card"),
    html.Div("Use the navigation to view projects, schedules, financials, risks, and reports.", className="card")
], className="vstack")
"""

dash_files["pmo_dash/pages/schedule.py"] = """
import dash
from dash import html, dcc, Input, Output, callback
import plotly.express as px
import pandas as pd
from ..services.tasks import list_projects, list_tasks

dash.register_page(__name__, path="/schedule", title="Schedule")

def _task_df(project_id: int) -> pd.DataFrame:
    rows = list_tasks(project_id)
    if not rows:
        return pd.DataFrame(columns=["Task", "Start", "Finish", "Status", "Progress"])
    return pd.DataFrame([{
        "Task": r.name,
        "Start": pd.to_datetime(r.start_date),
        "Finish": pd.to_datetime(r.end_date),
        "Status": r.status,
        "Progress": r.progress,
    } for r in rows])

layout = html.Div([
    html.Div([
        html.H3("Project Schedule (Gantt)"),
        dcc.Dropdown(
            id="schedule-project",
            options=[{"label": p.name, "value": p.id} for p in list_projects()],
            value=(list_projects()[0].id if list_projects() else None),
            placeholder="Select a project",
            style={"width":"360px"}
        ),
    ], className="hstack"),
    dcc.Graph(id="gantt-graph"),
], className="vstack card")

@callback(Output("gantt-graph", "figure"), Input("schedule-project", "value"))
def _render_gantt(project_id):
    if not project_id:
        return px.scatter()
    df = _task_df(project_id)
    if df.empty:
        return px.scatter(title="No tasks yet")
    fig = px.timeline(
        df, x_start="Start", x_end="Finish", y="Task",
        color="Status", title="Gantt",
        color_discrete_map={
            "done":"#16a34a",
            "blocked":"#dc2626",
            "in_progress":"#2563eb",
            "planned":"#6b7280"
        }
    )
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(margin=dict(l=40,r=40,b=40,t=60))
    return fig
"""

dash_files["pmo_dash/pages/projects.py"] = """
import dash
from dash import html
from ..services.tasks import list_projects
dash.register_page(__name__, path="/projects", title="Projects")
layout = html.Div([
    html.H3("Projects"),
    html.Ul([html.Li(p.name) for p in list_projects()]) or html.Div("No projects yet", className="muted")
], className="card")
"""

dash_files["pmo_dash/pages/financials.py"] = """
import dash
from dash import html
dash.register_page(__name__, path="/financials", title="Financials")
layout = html.Div([html.H3("Financials (placeholder)")], className="card")
"""

dash_files["pmo_dash/pages/risks.py"] = """
import dash
from dash import html
dash.register_page(__name__, path="/risks", title="Risks")
layout = html.Div([html.H3("Risks (placeholder)")], className="card")
"""

dash_files["pmo_dash/pages/reports.py"] = """
import dash
from dash import html
dash.register_page(__name__, path="/reports", title="Reports")
layout = html.Div([html.H3("Reports (placeholder)")], className="card")
"""

dash_files["pmo_dash/pages/settings.py"] = """
import dash
from dash import html
dash.register_page(__name__, path="/settings", title="Settings")
layout = html.Div([html.H3("Settings (placeholder)")], className="card")
"""

dash_files["pmo_dash/assets/styles.css"] = """
:root { --bg:#0b1020; --card:#12182a; --text:#e8edf7; --muted:#95a1c5; --accent:#4cc9f0; }
body { margin:0; font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, Arial; background:var(--bg); color:var(--text); }
.container { padding: 12px 16px; }
.header { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:8px 0; }
.app-title { margin:0; color:var(--text); }
.nav-bar { display:flex; gap:12px; flex-wrap:wrap; }
.nav-link { color:var(--muted); text-decoration:none; padding:6px 10px; border-radius:6px; background:var(--card); }
.nav-link:hover { color:var(--accent); }
.card { background:var(--card); padding:16px; border-radius:10px; box-shadow: 0 1px 3px rgba(0,0,0,.2); }
.grid { display:grid; gap:16px; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
.hstack { display:flex; gap:8px; align-items:center; }
.vstack { display:flex; flex-direction:column; gap:8px; }
input, select { background:#0f1530; color:var(--text); border:1px solid #2a355a; border-radius:6px; padding:8px; }
button { background:var(--accent); color:#08101d; border:none; padding:8px 12px; border-radius:6px; cursor:pointer; }
button:disabled { opacity:.6; cursor:not-allowed; }
.table { width:100%; border-collapse:collapse; }
.table th,.table td { padding:8px; border-bottom:1px solid #2a355a; text-align:left; }
"""

dash_files["pmo_dash/app.py"] = """
import dash
from dash import html, dcc
from .config import HOST, PORT, DEBUG
from .db import init_db
from .seed import seed_if_empty

app = dash.Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

app.layout = html.Div([
    html.Div([
        html.H2("Enterprise PMO Dashboard", className="app-title"),
        html.Nav([
            dcc.Link("Overview", href="/", className="nav-link"),
            dcc.Link("Projects", href="/projects", className="nav-link"),
            dcc.Link("Schedule", href="/schedule", className="nav-link"),
            dcc.Link("Financials", href="/financials", className="nav-link"),
            dcc.Link("Risks", href="/risks", className="nav-link"),
            dcc.Link("Reports", href="/reports", className="nav-link"),
            dcc.Link("Settings", href="/settings", className="nav-link"),
        ], className="nav-bar"),
    ], className="header"),
    dash.page_container
], className="container")

def main():
    init_db()
    seed_if_empty()
    app.run(host=HOST, port=PORT, debug=DEBUG)

if __name__ == "__main__":
    main()
"""

def main():
    base = pathlib.Path(".").resolve()

    # Write epmo-gantt
    epmo_root = base / "epmo-gantt"
    write_files(epmo_root, epmo_files)
    epmo_zip = base / "epmo-gantt.zip"
    if epmo_zip.exists(): epmo_zip.unlink()
    zip_dir(epmo_root, epmo_zip)

    # Write pmo-dash-app
    dash_root = base / "pmo-dash-app"
    write_files(dash_root, dash_files)
    dash_zip = base / "pmo-dash-app.zip"
    if dash_zip.exists(): dash_zip.unlink()
    zip_dir(dash_root, dash_zip)

    print("\\nCreated deliverables:")
    print(f" - {epmo_root}")
    print(f" - {epmo_zip}")
    print(f" - {dash_root}")
    print(f" - {dash_zip}")
    print("\\nNext steps:")
    print("1) For epmo-gantt:")
    print("   - cd epmo-gantt && cp .env.example .env  # set Supabase URL + ANON KEY")
    print("   - npm install && npm run dev")
    print("   - Open http://localhost:5173")
    print("   - Go to /projects and paste a Project UUID, then open schedule")
    print("2) For pmo-dash-app:")
    print("   - cd pmo-dash-app")
    print("   - python -m venv .venv && source .venv/bin/activate  # Windows: .venv\\\\Scripts\\\\activate")
    print("   - pip install -r requirements.txt && cp .env.example .env")
    print("   - python -m pmo_dash.app")
    print("   - Open http://127.0.0.1:8050")

if __name__ == "__main__":
    main()
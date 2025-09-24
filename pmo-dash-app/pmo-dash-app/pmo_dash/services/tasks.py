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

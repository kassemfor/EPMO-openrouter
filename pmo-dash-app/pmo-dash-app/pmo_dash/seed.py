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

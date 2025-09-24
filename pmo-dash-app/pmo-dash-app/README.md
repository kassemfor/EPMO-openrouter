# Enterprise PMO Dashboard (Dash/Plotly)

Gantt schedule using Plotly, SQLite by default with seeded project/tasks. Ready to switch to Postgres later.

## Quick start
1) Python 3.10+
2) python -m venv .venv
3) source .venv/bin/activate   (Windows: .venv\\Scripts\\activate)
4) pip install -r requirements.txt
5) cp .env.example .env
6) python -m pmo_dash.app
7) Open http://127.0.0.1:8050

## Switch to Postgres later
- Set DATABASE_URL in .env to e.g. postgresql+psycopg2://user:pass@host:5432/dbname
- pip install psycopg2-binary

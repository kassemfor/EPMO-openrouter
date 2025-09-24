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

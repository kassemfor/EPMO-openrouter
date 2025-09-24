import dash
from dash import html
from ..services.tasks import list_projects
dash.register_page(__name__, path="/projects", title="Projects")
layout = html.Div([
    html.H3("Projects"),
    html.Ul([html.Li(p.name) for p in list_projects()]) or html.Div("No projects yet", className="muted")
], className="card")

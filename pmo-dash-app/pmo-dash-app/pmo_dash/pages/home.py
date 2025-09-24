import dash
from dash import html
dash.register_page(__name__, path="/", title="Overview")
layout = html.Div([
    html.Div("Welcome to the Enterprise PMO Dashboard", className="card"),
    html.Div("Use the navigation to view projects, schedules, financials, risks, and reports.", className="card")
], className="vstack")

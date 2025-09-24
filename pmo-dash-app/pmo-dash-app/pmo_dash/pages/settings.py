import dash
from dash import html
dash.register_page(__name__, path="/settings", title="Settings")
layout = html.Div([html.H3("Settings (placeholder)")], className="card")

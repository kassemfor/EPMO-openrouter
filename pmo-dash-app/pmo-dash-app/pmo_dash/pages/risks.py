import dash
from dash import html
dash.register_page(__name__, path="/risks", title="Risks")
layout = html.Div([html.H3("Risks (placeholder)")], className="card")

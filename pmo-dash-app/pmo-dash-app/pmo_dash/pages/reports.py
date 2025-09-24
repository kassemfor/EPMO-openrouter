import dash
from dash import html
dash.register_page(__name__, path="/reports", title="Reports")
layout = html.Div([html.H3("Reports (placeholder)")], className="card")

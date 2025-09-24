import dash
from dash import html
dash.register_page(__name__, path="/financials", title="Financials")
layout = html.Div([html.H3("Financials (placeholder)")], className="card")

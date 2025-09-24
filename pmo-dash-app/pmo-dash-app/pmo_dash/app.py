import dash
from dash import html, dcc
from .config import HOST, PORT, DEBUG
from .db import init_db
from .seed import seed_if_empty

app = dash.Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server

app.layout = html.Div([
    html.Div([
        html.H2("Enterprise PMO Dashboard", className="app-title"),
        html.Nav([
            dcc.Link("Overview", href="/", className="nav-link"),
            dcc.Link("Projects", href="/projects", className="nav-link"),
            dcc.Link("Schedule", href="/schedule", className="nav-link"),
            dcc.Link("Financials", href="/financials", className="nav-link"),
            dcc.Link("Risks", href="/risks", className="nav-link"),
            dcc.Link("Reports", href="/reports", className="nav-link"),
            dcc.Link("Settings", href="/settings", className="nav-link"),
        ], className="nav-bar"),
    ], className="header"),
    dash.page_container
], className="container")

def main():
    init_db()
    seed_if_empty()
    app.run(host=HOST, port=PORT, debug=DEBUG)

if __name__ == "__main__":
    main()

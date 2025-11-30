from dash import dcc, html
import dash_bootstrap_components as dbc

def create_layout(app):
    return dbc.Container([
        # 1. Header
        dbc.Row([
            dbc.Col(html.H1("Real-Time Sales Monitor", className="text-center text-primary mb-4"), width=12)
        ]),

        # 2. KPI Cards (Top Row)
        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.H4("Total Revenue", className="card-title"),
                    html.H2(id="kpi-revenue", children="$0", className="text-success")
                ])
            ]), width=4),
            
            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.H4("Avg Transaction", className="card-title"),
                    html.H2(id="kpi-avg", children="$0", className="text-info")
                ])
            ]), width=4),
            
            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.H4("Top Category", className="card-title"),
                    html.H2(id="kpi-top-cat", children="-", className="text-warning")
                ])
            ]), width=4),
        ], className="mb-4"),

        # 3. Graphs (Bottom Row)
        dbc.Row([
            # Live Trend Line
            dbc.Col([
                dcc.Graph(id='live-trend-graph', animate=True)
            ], width=8),
            
            # Category Pie Chart
            dbc.Col([
                dcc.Graph(id='category-pie-graph')
            ], width=4),
        ]),

        # 4. The Interval Component (The Engine of Real-Time)
        # This ticks every 2000 milliseconds (2 seconds)
        dcc.Interval(
            id='interval-component',
            interval=2*1000, 
            n_intervals=0
        )
    ], fluid=True)
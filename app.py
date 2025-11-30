import dash
from dash.dependencies import Input, Output
import plotly.express as px
import dash_bootstrap_components as dbc
from src.layout import create_layout
from src.data_loader import get_new_data

# Initialize App with a Bootstrap Theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.LUX])
app.title = "Live Sales Dashboard"

# Set Layout
app.layout = create_layout(app)

# --- CALLBACKS ---
# This function triggers every time 'interval-component' ticks.
@app.callback(
    [Output('kpi-revenue', 'children'),
     Output('kpi-avg', 'children'),
     Output('kpi-top-cat', 'children'),
     Output('live-trend-graph', 'figure'),
     Output('category-pie-graph', 'figure')],
    [Input('interval-component', 'n_intervals')]
)
def update_metrics(n):
    # 1. Get latest data
    df = get_new_data()
    
    # 2. Calculate KPIs
    total_rev = df['Value'].sum()
    avg_txn = df['Value'].mean() if len(df) > 0 else 0
    
    if len(df) > 0:
        top_cat = df['Category'].mode()[0]
    else:
        top_cat = "N/A"

    # 3. Create Trend Graph (Line Chart)
    # Grouping by index (pseudo-time) for smoothness
    fig_trend = px.line(df, x=df.index, y='Value', color='Category', 
                        title='Live Transaction Stream', template='plotly_white')
    
    # 4. Create Category Graph (Donut Chart)
    df_cat = df.groupby('Category')['Value'].sum().reset_index()
    fig_pie = px.pie(df_cat, values='Value', names='Category', hole=0.4,
                     title='Revenue Distribution')

    # Return all outputs in order
    return (f"${total_rev:,.0f}", 
            f"${avg_txn:.0f}", 
            top_cat, 
            fig_trend, 
            fig_pie)

if __name__ == '__main__':
    # Debug=True allows hot-reloading (updates automatically when you save code)
    app.run_server(debug=True)
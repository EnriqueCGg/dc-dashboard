import plotly.express as px

def plot_pue_history(df):
    fig = px.line(df, x='Timestamp', y='PUE', title="PUE Efficiency Trend (U3)",
                  color_discrete_sequence=['#c9a84c']) # El dorado de tu guía
    fig.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    return fig

def plot_market_share(df):
    fig = px.pie(df, values='Investment_USD_M', names='Region', 
                 title="Mexico DC Investment Distribution (U4)",
                 hole=0.4, color_discrete_sequence=px.colors.sequential.Purples_r)
    fig.update_layout(template="plotly_dark")
    return fig
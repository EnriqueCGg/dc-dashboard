import streamlit as st
import pandas as pd
import plotly.express as px

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub | Market Intelligence",
    page_icon="🌎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS PARA DISEÑO ESTRATÉGICO Y MODO OSCURO
st.markdown("""
    <style>
    .stApp {
        background-color: #050a0f;
        color: #f0f2f6;
    }
    
    /* Títulos con peso visual */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 900 !important;
        letter-spacing: -0.04em !important;
        color: #ffffff !important;
    }

    /* Tarjetas de Métricas de Mercado */
    div[data-testid="metric-container"] {
        background: linear-gradient(145deg, #0a141d, #0f1e2b);
        border: 1px solid rgba(201, 168, 76, 0.4);
        padding: 25px;
        border-radius: 15px;
    }
    
    div[data-testid="stMetricValue"] {
        color: #e8c97a !important; /* Dorado claro */
    }

    /* Lista de Jugadores Clave */
    .player-tag {
        background-color: #1a2a3a;
        color: #c9a84c;
        padding: 5px 15px;
        border-radius: 20px;
        border: 1px solid #c9a84c;
        display: inline-block;
        margin: 5px;
        font-size: 0.85rem;
        font-weight: 600;
    }

    hr {
        border-top: 1px solid rgba(255,255,255,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
col_a, col_b = st.columns([3, 1])
with col_a:
    st.title("🌎 Market Intelligence Portal")
    st.markdown("📈 **Trend Analysis:** Mexico's Emerging Data Center Landscape")
with col_b:
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("**Focus:** Regional Nearshoring")

st.markdown("---")

# --- MARKET KPIs ---
m1, m2, m3 = st.columns(3)
with m1:
    st.metric("Market Valuation (2026)", "$4.5B USD", "+15.4% YoY")
with m2:
    st.metric("Regional Hubs", "4 Main Areas", "Yucatán Emerging")
with m3:
    st.metric("Avg. Growth Rate", "12.5%", "High Potential")

st.markdown("---")

# --- VISUALIZACIONES ---
c_left, c_right = st.columns(2)

with c_left:
    st.subheader("📈 Mexico Market Growth (USD Billions)")
    market_data = {"Year": [2022, 2023, 2024, 2025, 2026], "Size": [2.5, 2.9, 3.4, 3.9, 4.5]}
    df_market = pd.DataFrame(market_data)
    
    fig_market = px.line(df_market, x="Year", y="Size", markers=True)
    fig_market.update_traces(line_color='#c9a84c', line_width=4, marker=dict(size=10, color="white"))
    fig_market.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_market, use_container_width=True)

with c_right:
    st.subheader("📍 Regional Distribution (Active Nodes)")
    region_data = {"Region": ["Querétaro", "Monterrey", "CDMX", "Yucatán"], "Count": [50, 20, 15, 5]}
    df_region = pd.DataFrame(region_data)
    
    fig_region = px.pie(df_region, names="Region", values="Count", hole=0.5,
                        color_discrete_sequence=['#c9a84c', '#8a6d2d', '#5a461b', '#2a200a'])
    fig_region.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', showlegend=True)
    st.plotly_chart(fig_region, use_container_width=True)

st.markdown("---")

# --- INDUSTRY LEADERS & INSIGHTS ---
col_players, col_insights = st.columns([1, 2])

with col_players:
    st.subheader("🏆 Key Industry Players")
    players = ["AWS", "Azure", "Google Cloud", "KIO", "Equinix", "Oracle"]
    for p in players:
        st.markdown(f'<span class="player-tag">{p}</span>', unsafe_allow_html=True)

with col_insights:
    st.subheader("💡 Strategic Market Insights")
    st.markdown("""
    * **Nearshoring Impact:** Querétaro continues as the primary hub, but industrial decentralization is driving demand in the Southeast.
    * **The Yucatán Opportunity:** As a secure and stable region, Yucatán is positioned for **Edge Computing** nodes serving the Mayan Train area and tourism tech.
    * **Energy Constraints:** Future growth depends on the ability to secure clean energy PPA (Power Purchase Agreements).
    """)

# --- FOOTER ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #444; font-size: 0.7rem;'>"
    "UPY · MARKET INTELLIGENCE · UNIT 4 FINAL SUBMISSION · 2026"
    "</div>", 
    unsafe_allow_html=True
)
import streamlit as st
import pandas as pd
import plotly.express as px

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub | Energy Intelligence",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS PARA DISEÑO INDUSTRIAL MINIMALISTA
st.markdown("""
    <style>
    /* Estética Dark de alta gama */
    .stApp {
        background-color: #0d0d0d;
        color: #f2f2f2;
    }
    
    /* Títulos con tipografía técnica */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        color: #ffffff !important;
    }

    /* Tarjetas de Métricas con brillo ámbar (Calor/Energía) */
    div[data-testid="metric-container"] {
        background: rgba(255, 140, 0, 0.02);
        border: 1px solid rgba(201, 168, 76, 0.3);
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
    }
    
    div[data-testid="stMetricValue"] {
        color: #ffb347 !important; /* Ámbar brillante */
        font-family: 'Courier Prime', monospace;
    }

    /* Estilo de los insights */
    .insight-box {
        background-color: #161a1d;
        border-left: 4px solid #c9a84c;
        padding: 20px;
        border-radius: 5px;
        margin-top: 20px;
    }
    
    hr {
        border-top: 1px solid #2d2f39;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECCIÓN ---
col_title, col_status = st.columns([3, 1])

with col_title:
    st.title("🔋 Energy Intelligence Dashboard")
    st.markdown("⚡ **System Node:** Mérida, Yucatán | **Climate Condition:** High Thermal Stress")

with col_status:
    st.markdown("<br>", unsafe_allow_html=True)
    st.success("Infrastructure: **ACTIVE**")

st.markdown("---")

# --- DATOS REALISTAS ---
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "PUE": [1.55, 1.58, 1.60, 1.62, 1.65, 1.63],
    "Energy_MWh": [1200, 1250, 1300, 1380, 1450, 1420]
}
df = pd.DataFrame(data)

# --- MÉTRICAS (KPIs) ---
st.subheader("Real-Time Efficiency Metrics")
kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric("Current PUE Index", f"{df['PUE'].iloc[-1]}", "Critical", delta_color="inverse")
with kpi2:
    st.metric("Total Consumption", f"{df['Energy_MWh'].iloc[-1]} MWh", "+70 MWh")
with kpi3:
    st.metric("Cooling Overhead", "42%", "High Load")

st.markdown("---")

# --- VISUALIZACIÓN ANALÍTICA ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📊 PUE Trend (Thermal Impact)")
    # Gráfica PUE personalizada con estilo oscuro
    fig_pue = px.line(df, x="Month", y="PUE", markers=True)
    fig_pue.update_traces(line_color='#c9a84c', marker=dict(size=10, color='#ffffff'))
    fig_pue.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color="#888"
    )
    st.plotly_chart(fig_pue, use_container_width=True)

with col_right:
    st.subheader("🔥 Monthly Energy Load")
    # Gráfica de Barras con gradiente
    fig_energy = px.bar(df, x="Month", y="Energy_MWh")
    fig_energy.update_traces(marker_color='#ff8c00', opacity=0.8)
    fig_energy.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color="#888"
    )
    st.plotly_chart(fig_energy, use_container_width=True)

st.markdown("---")

# --- INSIGHTS (Estratégicos U4) ---
st.subheader("⚠️ Operational Strategic Insights")

st.markdown(f"""
<div class="insight-box">
    <strong>1. Thermal Correlation:</strong> The data confirms a direct correlation between Yucatan's seasonal temperature peaks and PUE degradation (Target: 1.2, Current: {df['PUE'].iloc[-1]}).<br><br>
    <strong>2. Load Peak Management:</strong> Energy consumption hit critical levels in May (1450 MWh). Implementing immersion cooling is recommended for high-load racks.<br><br>
    <strong>3. Sustainability Opportunity:</strong> Transitioning to solar or wind energy could mitigate the cost impact of the 15% consumption increase observed since January.
</div>
""", unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #333; font-size: 0.7rem;'>"
    "UPY · DATA CENTERS · UNIT 3 & 4 · APRIL 2026"
    "</div>", 
    unsafe_allow_html=True
)
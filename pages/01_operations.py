import streamlit as st
import pandas as pd

# 1. Configuración de la página (Modo oscuro forzado por CSS)
st.set_page_config(
    page_title="Yucatán Data Hub | Operations",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Inyección de CSS para diseño Minimalista y Profesional
st.markdown("""
    <style>
    /* Fondo y tipografía base */
    .stApp {
        background-color: #0a0a0b;
        color: #e0e0e0;
    }
    
    /* Estilo de Tarjetas de Métricas (Glassmorphism) */
    div[data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(201, 168, 76, 0.2);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.8);
    }
    
    label[data-testid="stMetricLabel"] {
        color: #888 !important;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        font-size: 0.75rem !important;
    }
    
    div[data-testid="stMetricValue"] {
        color: #c9a84c !important; /* Dorado UPY */
        font-weight: 700 !important;
    }

    /* Títulos y Subtítulos */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 800 !important;
        letter-spacing: -0.03em !important;
    }
    
    /* Personalización del Dataframe */
    .stDataFrame {
        border: 1px solid #2d2f39;
        border-radius: 8px;
    }

    /* Divisores */
    hr {
        border-top: 1px solid rgba(201, 168, 76, 0.15);
    }

    /* Sidebar minimalista */
    section[data-testid="stSidebar"] {
        background-color: #050505;
        border-right: 1px solid #1a1a1a;
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
col_head, col_info = st.columns([2, 1])

with col_head:
    st.title("⚡ Operations Dashboard")
    st.caption("Yucatán Data Hub · Regional Infrastructure Intelligence")

with col_info:
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("**Status:** Operational | **Region:** Mérida, Yuc.")

st.markdown("---")

# --- KPIs (Unidad 3: Administration) ---
st.subheader("Service Level Agreement (SLA) Monitor")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Global Uptime", "99.982%", "+0.002%")
with col2:
    st.metric("Monthly Incidents", "3", "-1")
with col3:
    st.metric("MTTR", "1.2 hrs", "-0.3h")
with col4:
    st.metric("Power Load", "450 kW", "Stable")

st.markdown("---")

# --- ÁREA TÉCNICA ---
col_left, col_right = st.columns([3, 2])

with col_left:
    st.subheader("Incident Log (Real-time)")
    data = {
        "Date": ["2026-04-02", "2026-04-10", "2026-04-18"],
        "Type": ["Cooling Alert", "Power Fluctuation", "Network Latency"],
        "Severity": ["Medium", "High", "Low"],
        "Status": ["Resolved", "Resolved", "Resolved"]
    }
    df = pd.DataFrame(data)
    # Estilo de tabla minimalista
    st.dataframe(df, use_container_width=True, hide_index=True)

with col_right:
    st.subheader("MAC Operations")
    mac_data = {
        "Operation": ["Server Install", "Rack Config", "Upgrades"],
        "Requests": [12, 5, 8]
    }
    mac_df = pd.DataFrame(mac_data)
    # Gráfico con colores dorados/oscuros
    st.bar_chart(mac_df.set_index("Operation"), color="#c9a84c")

st.markdown("---")

# --- INSIGHTS ESTRATÉGICOS (Unidad 4: Market & Strategy) ---
st.subheader("Operational Insights & Strategy")
insight_col1, insight_col2 = st.columns(2)

with insight_col1:
    st.markdown("""
    - **Infrastructure Integrity:** High uptime (99.982%) meets Tier III standards.
    - **Incident Efficiency:** Low MTTR indicates a highly efficient response team.
    """)

with insight_col2:
    st.markdown("""
    - **Regional Growth:** Increasing MAC operations reflect Yucatan's business expansion.
    - **Energy Focus:** Cooling and power remain the primary focus for environmental alerts.
    """)

# --- FOOTER ---
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #444; font-size: 0.8rem; letter-spacing: 0.1em;'>"
    "UPY DATA CENTERS PROJECT · E-CED-2 · 2026"
    "</div>", 
    unsafe_allow_html=True
)
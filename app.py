import streamlit as st
import pandas as pd
# Importa tus utilerías de datos si las tienes
# from utils.data_loader import get_yucatan_dc_data 

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS PARA MODO OSCURO MINIMALISTA Y PROFESIONAL
st.markdown("""
    <style>
    /* Fondo principal y sidebar */
    .stApp {
        background-color: #0e1117;
        color: #f5f5f0;
    }
    
    /* Encabezados con tipografía limpia */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #ffffff !important;
    }

    /* Estilo para las métricas (Tarjetas minimalistas) */
    [data-testid="stMetricValue"] {
        font-size: 2.2rem !important;
        font-weight: 600 !important;
        color: #c9a84c !important; /* Dorado profesional */
    }
    
    div[data-testid="metric-container"] {
        background-color: #1a1c23;
        border: 1px solid #2d2f39;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }

    /* Botones y Sidebar */
    .stButton>button {
        background-color: #c9a84c;
        color: black;
        border-radius: 5px;
        border: none;
        font-weight: 600;
    }
    
    section[data-testid="stSidebar"] {
        background-color: #0a0a0a;
        border-right: 1px solid #2d2f39;
    }

    /* Líneas divisorias sutiles */
    hr {
        margin: 2em 0;
        border: 0;
        border-top: 1px solid #2d2f39;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. ENCABEZADO MINIMALISTA
st.title("⚡ Yucatán Data Hub")
st.caption("Infrastructure Management & Analytics | E-CED-2 Project")

# 4. KPI SECTION (MÉTRICAS)
st.markdown("### Operational Overview")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(label="Current PUE", value="1.25", delta="-0.02", delta_color="normal")
with col2:
    st.metric(label="SLA Compliance", value="99.99%", delta="Stable")
with col3:
    st.metric(label="Total Load", value="4.2 MW", delta="High", delta_color="inverse")
with col4:
    st.metric(label="Active Nodes", value="24", delta="+2")

st.markdown("---")

# 5. ÁREA DE DATOS / GRÁFICOS
c1, c2 = st.columns([2, 1])

with c1:
    st.markdown("#### Power Usage Effectiveness (PUE) Trend")
    # Simulación de gráfico minimalista
    chart_data = pd.DataFrame({'PUE': [1.32, 1.30, 1.28, 1.26, 1.25]})
    st.line_chart(chart_data)

with c2:
    st.markdown("#### Regional Distribution")
    st.write("Mérida Hub: **Active**")
    st.write("Umán Node: **Pending**")
    st.write("Progreso Link: **Online**")
    

# 6. FOOTER PROFESIONAL
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #555; font-size: 0.8rem;'>"
    "UPY · Data Science & AI · Mérida, Yucatán · 2026"
    "</div>", 
    unsafe_allow_html=True
)
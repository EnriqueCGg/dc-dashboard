import streamlit as st
import pandas as pd
import plotly.express as px

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed" 
)

# 2. CSS DE ALTA GAMA (DARK MINIMALIST)
st.markdown("""
    <style>
    /* Fondo Neutro Profundo */
    .stApp {
        background-color: #050505;
        color: #d1d1d1;
    }
    
    /* Títulos Metálicos (Degradado Blanco-Plata) */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 800 !important;
        background: linear-gradient(180deg, #FFFFFF 40%, #888888 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.04em !important;
    }

    /* Estilo de Métricas (Tarjetas Flotantes) */
    div[data-testid="metric-container"] {
        background-color: #0d0d0d;
        border: 1px solid #1a1a1a;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    }
    
    [data-testid="stMetricValue"] {
        font-size: 2.4rem !important;
        font-weight: 700 !important;
        color: #c9a84c !important;
    }

    /* Etiquetas de métricas en gris suave */
    [data-testid="stMetricLabel"] {
        color: #888888 !important;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        font-size: 0.75rem !important;
    }

    /* Líneas divisorias casi invisibles */
    hr {
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        margin: 2.5em 0;
    }

    /* Sidebar Estilizada */
    section[data-testid="stSidebar"] {
        background-color: #0a0a0a !important;
        border-right: 1px solid #1a1a1a;
    }

    /* Ocultar elementos innecesarios */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# 3. SIDEBAR (Navegación y Mensaje)
with st.sidebar:
    st.markdown("### 🌐 Operations")
    st.info("Use this menu to navigate through the different sections of the infrastructure.")

# 4. ENCABEZADO
col_title, col_ver = st.columns([4, 1])
with col_title:
    st.title("Yucatán Data Hub")
    st.markdown("<p style='color:#555; margin-top:-20px; font-weight:500;'>Infrastructure Management & Analytics | Merida-01</p>", unsafe_allow_html=True)
with col_ver:
    st.markdown("<div style='text-align:right; color:#c9a84c; font-size:0.7rem; padding-top:10px;'>VER. 2.4.0-RELEASE</div>", unsafe_allow_html=True)

st.markdown("---")

# 5. KPI SECTION
col1, col2, col3, col4 = st.columns(4)
col1.metric("Current PUE", "1.25", "-0.02")
col2.metric("SLA Compliance", "99.99%", "Stable")
col3.metric("Total Load", "4.2 MW", "+0.4")
col4.metric("Active Nodes", "24", "+2")

st.markdown("---")

# 6. DATA AREA
c1, c2 = st.columns([2.5, 1])

with c1:
    st.markdown("### Efficiency Performance")
    # Datos de simulación
    chart_data = pd.DataFrame({
        'Step': ["01", "02", "03", "04", "05"],
        'PUE': [1.32, 1.30, 1.28, 1.26, 1.25]
    })
    
    fig = px.line(chart_data, x="Step", y="PUE", markers=True)
    fig.update_traces(
        line_color='#c9a84c', 
        line_width=3, 
        marker=dict(size=10, color="#050505", line=dict(width=2, color="#c9a84c"))
    )
    fig.update_layout(
        height=320,
        margin=dict(l=0, r=0, t=10, b=0),
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis=dict(showgrid=True, gridcolor='#151515', title=""),
        xaxis=dict(showgrid=False, title="")
    )
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

with c2:
    st.markdown("### Regional Status")
    st.markdown("""
    <div style="background:rgba(255,255,255,0.02); padding:20px; border-radius:10px; border:1px solid #1a1a1a;">
        <p style="color:#888; font-size:0.9rem; margin-bottom:15px;">Operational distribution of core nodes in the Southeast corridor.</p>
        <div style="display:flex; justify-content:space-between; margin-bottom:10px;">
            <span style="color:#eee;">Mérida Hub</span>
            <span style="color:#00ff41; font-weight:bold;">ACTIVE</span>
        </div>
        <div style="display:flex; justify-content:space-between; margin-bottom:10px;">
            <span style="color:#eee;">Umán Node</span>
            <span style="color:#c9a84c; font-weight:bold;">PENDING</span>
        </div>
        <div style="display:flex; justify-content:space-between;">
            <span style="color:#eee;">Progreso Link</span>
            <span style="color:#00ff41; font-weight:bold;">ONLINE</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# 7. FOOTER
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #333; font-size: 0.65rem; letter-spacing:0.3em;'>"
    "ENRIQUE CHI GONGORA · DATA SCIENCE & AI · UPY 2026"
    "</div>", 
    unsafe_allow_html=True
)
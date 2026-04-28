import streamlit as st
import pandas as pd
import plotly.express as px

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub | Future Tech",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS PARA DISEÑO PREMIUM (METALLIC & CYBER-DARK)
st.markdown("""
    <style>
    /* Fondo oscuro profundo con matiz neutro */
    .stApp {
        background: radial-gradient(circle at top right, #111111, #050505);
        color: #d1d1d1;
    }
    
    /* Títulos con degradado metálico sutil (Blanco a Gris Plata) */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 800 !important;
        background: linear-gradient(180deg, #FFFFFF 40%, #888888 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.04em !important;
        margin-bottom: 15px !important;
    }

    /* Tarjetas de Recomendaciones con borde dorado sutil */
    .tech-card {
        background: rgba(255, 255, 255, 0.02);
        border-left: 2px solid #c9a84c;
        padding: 20px;
        border-radius: 4px;
        margin-bottom: 15px;
        color: #b0b0b0;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    /* Etiqueta superior minimalista */
    .insight-label {
        color: #c9a84c;
        font-size: 0.7rem;
        font-weight: 700;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        margin-bottom: -10px;
    }

    /* Separadores elegantes */
    hr {
        border-top: 1px solid rgba(255, 255, 255, 0.05);
    }

    /* Estilo de Dataframe integrado */
    .stDataFrame {
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECCIÓN ---
st.markdown('<p class="insight-label">Strategic Forecast</p>', unsafe_allow_html=True)
col_t, col_l = st.columns([3, 1])
with col_t:
    st.title("Emerging Tech Roadmap")
    st.markdown("<p style='color:#666; margin-top:-15px;'>Horizon 2024–2030 | Next-Generation Infrastructure Systems</p>", unsafe_allow_html=True)
with col_l:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:right; color:#c9a84c; font-size:0.75rem; font-weight:bold; letter-spacing:1px;'>TREND: ACCELERATING</div>", unsafe_allow_html=True)

st.markdown("---")

# --- VISUALIZACIÓN DE ADOPCIÓN (PLOTLY DARK) ---
st.subheader("Technology Adoption Projection")
data = {
    "Year": [2024, 2025, 2026, 2027, 2028, 2029, 2030],
    "Adoption": [18, 32, 48, 62, 75, 88, 96]
}
df = pd.DataFrame(data)

fig = px.line(df, x="Year", y="Adoption")
fig.update_traces(
    line_color='#c9a84c', 
    line_width=2, 
    mode='lines+markers',
    marker=dict(size=10, color="#050505", line=dict(width=2, color="#c9a84c"))
)
fig.update_layout(
    height=280,
    margin=dict(l=0, r=0, t=20, b=0),
    template="plotly_dark",
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    yaxis_title=None,
    xaxis_title=None,
    xaxis=dict(showgrid=False),
    yaxis=dict(showgrid=True, gridcolor='#1a1a1a')
)
st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

st.markdown("---")

# --- TECNOLOGÍAS CLAVE Y RECOMENDACIONES ---
c1, c2 = st.columns([2, 3])

with c1:
    st.subheader("Strategic Tech Stack")
    tech_data = {
        "Technology": ["AI-Driven DC", "Edge Computing", "Liquid Cooling", "AIOps"],
        "Impact": ["Critical", "High", "Critical", "High"]
    }
    st.dataframe(pd.DataFrame(tech_data), use_container_width=True, hide_index=True)

with c2:
    st.subheader("Executive Recommendations")
    st.markdown("""
    <div class="tech-card">
        <b style="color:#eee">Latency Optimization:</b> Despliegue de nodos Edge en el corredor tecnológico Mérida-Progreso para soportar cargas de IA en tiempo real.
    </div>
    <div class="tech-card">
        <b style="color:#eee">Thermal Innovation:</b> Transición hacia refrigeración líquida (Liquid-to-chip) para gestionar densidades superiores a 50kW por rack.
    </div>
    <div class="tech-card">
        <b style="color:#eee">Operational Autonomy:</b> Implementación de AIOps para mantenimiento predictivo, reduciendo el OpEx en un 35% para 2027.
    </div>
    """, unsafe_allow_html=True)

# --- CIERRE ---
st.markdown("<br>", unsafe_allow_html=True)
st.info("La convergencia de IA y Liquid Cooling representa la principal ventaja competitiva para el ciclo 2026-2028.")

# --- FOOTER ---
st.markdown(
    "<div style='text-align: center; color: #333; font-size: 0.65rem; margin-top:60px; letter-spacing:0.3em;'>"
    "ENRIQUE CHI GONGORA · DATA CENTER · 2026"
    "</div>", 
    unsafe_allow_html=True
)
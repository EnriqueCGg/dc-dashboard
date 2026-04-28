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

# 2. CSS PARA DISEÑO VANGUARDISTA (CYBER-DARK)
st.markdown("""
    <style>
    /* Fondo con un sutil degradado radial */
    .stApp {
        background: radial-gradient(circle at top right, #1a1a2e, #0a0a0a);
        color: #f5f5f0;
    }
    
    /* Títulos con tipografía futurista y espaciado */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 900 !important;
        background: linear-gradient(90deg, #ffffff, #c9a84c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.05em !important;
    }

    /* Tarjetas de Recomendaciones con efecto Glassmorphism */
    .tech-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(201, 168, 76, 0.2);
        padding: 25px;
        border-radius: 15px;
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }

    /* Estilo para los KPI de adopción */
    div[data-testid="stMetricValue"] {
        color: #e8c97a !important;
        font-family: 'Courier Prime', monospace;
    }

    hr {
        border-top: 1px solid rgba(201, 168, 76, 0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECCIÓN ---
col_t, col_l = st.columns([3, 1])
with col_t:
    st.title("🚀 Emerging Tech Roadmap")
    st.markdown("🌐 **Horizon 2024–2030:** Next-Gen Infrastructure & AI Integration")
with col_l:
    st.markdown("<br>", unsafe_allow_html=True)
    st.warning("Trend: **Accelerating**")

st.markdown("---")

# --- VISUALIZACIÓN DE ADOPCIÓN ---
st.subheader("📈 Technology Adoption Projection")
data = {
    "Year": [2024, 2025, 2026, 2027, 2028, 2029, 2030],
    "Adoption": [20, 30, 45, 60, 70, 80, 90]
}
df = pd.DataFrame(data)

fig = px.line(df, x="Year", y="Adoption", markers=True)
fig.update_traces(line_color='#c9a84c', line_width=3, marker=dict(size=12, color="#ffffff", symbol="diamond"))
fig.update_layout(
    template="plotly_dark",
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    yaxis_title="Adoption Level (%)",
    xaxis=dict(showgrid=False),
    yaxis=dict(showgrid=True, gridcolor='#1a1a1a')
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# --- TECNOLOGÍAS CLAVE ---
c1, c2 = st.columns([2, 2])

with c1:
    st.subheader("🛠️ Strategic Tech Stack")
    tech_data = {
        "Technology": ["AI-Driven DC", "Edge Computing", "Liquid Cooling", "AIOps Automation"],
        "Strategic Impact": ["Critical", "High", "Critical", "High"]
    }
    st.dataframe(pd.DataFrame(tech_data), use_container_width=True, hide_index=True)

with c2:
    st.subheader("💡 Strategic Recommendations")
    st.markdown("""
    <div class="tech-card">
        <strong>• Latency Optimization:</strong> Deploy Edge nodes in Mérida tech corridor.<br>
        <strong>• Thermal Innovation:</strong> Implement liquid cooling for high-density AI racks.<br>
        <strong>• Predictive Ops:</strong> Integrate AIOps to reduce human intervention by 40%.<br>
        <strong>• Green Energy:</strong> 100% renewable goal by 2028 to offset PUE costs.
    </div>
    """, unsafe_allow_html=True)

# --- CIERRE ESTRATÉGICO (Insight Final) ---
st.markdown("---")
st.subheader("🎯 Final Executive Insight")
st.info("""
The future of data centers in Yucatán depends on a three-pillar strategy: 
Energy Resilience, AI-driven automation, and Hyper-local Edge deployment. 
Those who adapt to liquid cooling in our tropical climate will lead the Southeast market.
""")

# --- FOOTER ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #444; font-size: 0.7rem; letter-spacing: 0.2em;'>"
    "UPY · DC-OPS PROJECT · UNIT 4 SUBMISSION · 2026"
    "</div>", 
    unsafe_allow_html=True
)
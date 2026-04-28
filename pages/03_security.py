import streamlit as st
import pandas as pd

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(
    page_title="Yucatán Data Hub | Security Ops",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. CSS PARA DISEÑO DE CENTRO DE COMANDO (MODO OSCURO)
st.markdown("""
    <style>
    .stApp {
        background-color: #050505;
        color: #e0e0e0;
    }
    
    /* Títulos con impacto */
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        color: #ffffff !important;
    }

    /* Tarjetas de Métricas con alerta visual */
    div[data-testid="metric-container"] {
        background: rgba(255, 0, 0, 0.02);
        border: 1px solid rgba(201, 168, 76, 0.3);
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.7);
    }
    
    div[data-testid="stMetricValue"] {
        color: #ff4b4b !important; /* Rojo de alerta suave */
        font-family: 'Inter', sans-serif;
    }

    /* Estilo para los bloques de texto de seguridad */
    .security-card {
        background-color: #121212;
        border-left: 5px solid #ff4b4b;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 20px;
        font-size: 0.9rem;
    }

    /* Línea divisoria elegante */
    hr {
        border-top: 1px solid rgba(201, 168, 76, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER SECCIÓN ---
col_t, col_s = st.columns([3, 1])

with col_t:
    st.title("🔐 Security & Compliance Command")
    st.markdown("🚨 **Active Monitoring:** 24/7 Security Operations Center (SOC)")

with col_s:
    st.markdown("<br>", unsafe_allow_html=True)
    st.error("System Status: **SECURED**")

st.markdown("---")

# --- MÉTRICAS CRÍTICAS ---
st.subheader("Real-Time Security Metrics")
m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("Critical Incidents", "1", "-1", delta_color="normal")
with m2:
    st.metric("Unauthorized Access", "5", "+2", delta_color="inverse")
with m3:
    st.metric("Fire System Test", "PASS", "Stable")
with m4:
    st.metric("Compliance Score", "94%", "+2%")

st.markdown("---")

# --- COMPLIANCE & RISK ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📋 ISO 27001 / TIA-942 Compliance")
    compliance_data = {
        "Control": ["Access Control", "CCTV Surveillance", "Fire Detection", "Redundant Power", "DR Plan"],
        "Status": ["✅ Compliant", "✅ Compliant", "✅ Compliant", "⚠️ Partial", "✅ Compliant"]
    }
    st.table(pd.DataFrame(compliance_data)) # Usamos table para un look más estático y limpio

with col_right:
    st.subheader("🛡️ Physical Security Protocols")
    st.markdown("""
    <div class="security-card">
        <strong>• Biometric Authentication:</strong> Dual-layer (Fingerprint + RFID).<br>
        <strong>• Perimeter Control:</strong> Multi-layer fencing with motion sensors.<br>
        <strong>• CCTV Infrastructure:</strong> AI-powered 24/7 facial recognition.<br>
        <strong>• Human Guarding:</strong> Armed on-site personnel with 15-min rotation.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- ANÁLISIS DE RIESGO ---
st.subheader("⚠️ Risk Assessment & Mitigation Strategy")

risk_data = {
    "Risk Factor": ["Overheating (Yucatán Climate)", "Power Failure", "Unauthorized Entry"],
    "Impact": ["High", "High", "Medium"],
    "Mitigation Strategy": ["Precision Cooling + Redundancy", "Dual UPS + Diesel Generators", "Biometric Multi-factor Auth"]
}
st.dataframe(pd.DataFrame(risk_data), use_container_width=True, hide_index=True)

# --- INSIGHTS (Estratégicos U4) ---
st.markdown("---")
st.subheader("💡 Strategic Security Insights")

i1, i2 = st.columns(2)
with i1:
    st.info("**Infrastructure:** Strong adherence to ISO standards, but power redundancy remains a partial risk due to regional grid instability.")
with i2:
    st.warning("**Monitoring:** Recent increase in unauthorized access attempts suggests a need to upgrade from RFID to mobile-token authentication.")

# --- FOOTER ---
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    "<div style='text-align: center; color: #333; font-size: 0.7rem;'>"
    "UPY · DATA CENTERS · SECURITY DASHBOARD · 2026"
    "</div>", 
    unsafe_allow_html=True
)
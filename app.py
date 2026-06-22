import streamlit as st

st.set_page_config(
    page_title="Smart City Analytics",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ Smart City Analytics Platform")

st.markdown("""
### AI-Powered Urban Intelligence Dashboard

Monitor:

- 🚦 Traffic Prediction
- 🌫 Pollution Forecasting
- 🚔 Crime Analytics
- 🗺 GIS Mapping
- 🌦 Weather Monitoring
- 📡 IoT Sensors
- ⚡ Resource Optimization
- 📊 Reports & Analytics
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Traffic Index", "82%")

with col2:
    st.metric("AQI", "145")

with col3:
    st.metric("Energy Usage", "78%")

with col4:
    st.metric("Crime Risk", "Low")

st.success("Use the sidebar to access all modules.")
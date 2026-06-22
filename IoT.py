import streamlit as st
import pandas as pd
import plotly.express as px
import random
from datetime import datetime

st.title("📡 IoT Sensor Analytics")

st.markdown("""
### Smart City Live Sensor Monitoring

Monitor:

- 🚦 Traffic Sensors
- 🌫 Air Quality Sensors
- ⚡ Energy Sensors
- 💧 Water Sensors
- 🛰 Device Health
""")

# ==========================
# Generate Sensor Values
# ==========================

traffic_sensor = random.randint(200, 1000)

aqi_sensor = random.randint(50, 250)

energy_sensor = random.randint(400, 1200)

water_sensor = random.randint(1000, 5000)

# ==========================
# KPI Cards
# ==========================

st.subheader("📊 Live Sensor Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🚦 Traffic",
        traffic_sensor
    )

with col2:
    st.metric(
        "🌫 AQI",
        aqi_sensor
    )

with col3:
    st.metric(
        "⚡ Energy",
        f"{energy_sensor} kWh"
    )

with col4:
    st.metric(
        "💧 Water",
        f"{water_sensor} L"
    )

st.markdown("---")

# ==========================
# Sensor Health
# ==========================

st.subheader("🛰 Sensor Status")

sensor_status = pd.DataFrame({
    "Sensor":[
        "Traffic Sensor",
        "AQI Sensor",
        "Energy Sensor",
        "Water Sensor"
    ],

    "Status":[
        "Online",
        "Online",
        "Online",
        "Online"
    ],

    "Last Update":[
        datetime.now().strftime("%H:%M:%S")
    ] * 4
})

st.dataframe(
    sensor_status,
    use_container_width=True
)

st.markdown("---")

# ==========================
# Sensor Trends
# ==========================

trend_df = pd.DataFrame({
    "Hour":[
        1,2,3,4,5,6,7,8
    ],

    "Traffic":[
        random.randint(200,1000)
        for _ in range(8)
    ],

    "AQI":[
        random.randint(50,250)
        for _ in range(8)
    ],

    "Energy":[
        random.randint(400,1200)
        for _ in range(8)
    ]
})

st.subheader("📈 Traffic Trend")

fig1 = px.line(
    trend_df,
    x="Hour",
    y="Traffic",
    markers=True
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.subheader("🌫 AQI Trend")

fig2 = px.line(
    trend_df,
    x="Hour",
    y="AQI",
    markers=True
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("⚡ Energy Consumption Trend")

fig3 = px.area(
    trend_df,
    x="Hour",
    y="Energy"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.markdown("---")

# ==========================
# Alerts
# ==========================

st.subheader("🚨 Smart Alerts")

alerts = []

if traffic_sensor > 800:
    alerts.append(
        "Heavy Traffic Detected"
    )

if aqi_sensor > 150:
    alerts.append(
        "Poor Air Quality Detected"
    )

if energy_sensor > 1000:
    alerts.append(
        "High Energy Consumption"
    )

if water_sensor < 1500:
    alerts.append(
        "Low Water Availability"
    )

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success(
        "No Critical Alerts"
    )

st.markdown("---")

# ==========================
# Recommendations
# ==========================

st.subheader("⚡ AI Recommendations")

recommendations = []

if traffic_sensor > 800:
    recommendations.append(
        "Increase public transport frequency."
    )

if aqi_sensor > 150:
    recommendations.append(
        "Reduce industrial emissions."
    )

if energy_sensor > 1000:
    recommendations.append(
        "Shift load during peak hours."
    )

if water_sensor < 1500:
    recommendations.append(
        "Optimize water distribution."
    )

if not recommendations:
    recommendations.append(
        "All systems operating normally."
    )

for item in recommendations:
    st.info(item)

st.success(
    "IoT Monitoring System Active"
)
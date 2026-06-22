import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.title("🌦️ Smart Weather Monitoring")

st.markdown("""
Monitor:

- Temperature
- Humidity
- Wind Speed
- Pressure
- Visibility
- Live Weather Conditions
""")

# ==========================
# DEMO MODE
# ==========================

DEMO_MODE = True

if DEMO_MODE:

    city = st.selectbox(
        "Select City",
        [
            "Pune",
            "Mumbai",
            "Delhi",
            "Bangalore",
            "Hyderabad"
        ]
    )

    temperature = 31
    humidity = 72
    wind_speed = 12
    pressure = 1012
    visibility = 8
    weather = "Cloudy"

else:

    API_KEY = "f70ffe81489703f1b3dcefe5a2b2465c"

    city = st.text_input(
        "Enter City",
        "Pune"
    )

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    data = response.json()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    pressure = data["main"]["pressure"]
    wind_speed = data["wind"]["speed"]
    visibility = data["visibility"] / 1000
    weather = data["weather"][0]["main"]

# ==========================
# KPI Cards
# ==========================

st.subheader("📊 Live Weather Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🌡 Temperature",
        f"{temperature} °C"
    )

with col2:
    st.metric(
        "💧 Humidity",
        f"{humidity}%"
    )

with col3:
    st.metric(
        "💨 Wind Speed",
        f"{wind_speed} km/h"
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "📈 Pressure",
        f"{pressure} hPa"
    )

with col5:
    st.metric(
        "👁 Visibility",
        f"{visibility} km"
    )

with col6:
    st.metric(
        "☁ Condition",
        weather
    )

st.markdown("---")

# ==========================
# Forecast Simulation
# ==========================

forecast_df = pd.DataFrame({
    "Day":[
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun"
    ],

    "Temperature":[
        31,
        32,
        30,
        29,
        33,
        34,
        31
    ]
})

st.subheader("📈 7-Day Temperature Forecast")

fig = px.line(
    forecast_df,
    x="Day",
    y="Temperature",
    markers=True,
    title="Weekly Temperature Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

# ==========================
# Weather Alerts
# ==========================

st.subheader("🚨 Weather Alerts")

if temperature > 35:
    st.error(
        "Extreme Heat Alert"
    )

elif temperature > 30:
    st.warning(
        "Warm Weather Advisory"
    )

else:
    st.success(
        "Weather Conditions Normal"
    )

if humidity > 80:
    st.warning(
        "High Humidity Detected"
    )

st.markdown("---")

# ==========================
# Smart Recommendations
# ==========================

st.subheader("⚡ AI Recommendations")

recommendations = []

if temperature > 30:
    recommendations.append(
        "Increase water distribution."
    )

if humidity > 70:
    recommendations.append(
        "Monitor drainage systems."
    )

if wind_speed > 20:
    recommendations.append(
        "Issue high-wind advisory."
    )

if not recommendations:
    recommendations.append(
        "Weather conditions are stable."
    )

for item in recommendations:
    st.info(item)

st.success(
    "Weather Monitoring System Active"
)
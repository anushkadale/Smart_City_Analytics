import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Dashboard",
    layout="wide"
)

st.title("📊 Smart City Dashboard")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🚦 Traffic Index",
        value="82%",
        delta="+5%"
    )

with col2:
    st.metric(
        label="🌫 AQI",
        value="145",
        delta="-8"
    )

with col3:
    st.metric(
        label="⚡ Energy Usage",
        value="78%",
        delta="+2%"
    )

with col4:
    st.metric(
        label="🚔 Crime Risk",
        value="Low",
        delta="-10%"
    )

st.markdown("---")

# Traffic Trend
traffic_df = pd.DataFrame({
    "Hour": [6, 8, 10, 12, 14, 16, 18, 20],
    "Vehicles": [120, 450, 300, 280, 260, 500, 650, 400]
})

fig1 = px.line(
    traffic_df,
    x="Hour",
    y="Vehicles",
    markers=True,
    title="Traffic Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# City Overview
col5, col6 = st.columns(2)

with col5:

    pollution_df = pd.DataFrame({
        "Area": ["North", "South", "East", "West"],
        "AQI": [120, 180, 90, 150]
    })

    fig2 = px.bar(
        pollution_df,
        x="Area",
        y="AQI",
        title="Area-wise AQI"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

with col6:

    crime_df = pd.DataFrame({
        "Area": ["North", "South", "East", "West"],
        "Cases": [25, 40, 18, 30]
    })

    fig3 = px.pie(
        crime_df,
        names="Area",
        values="Cases",
        hole=0.5,
        title="Crime Distribution"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

st.markdown("---")

st.subheader("🏙 City Status")

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:
    st.success("Traffic Flow: Stable")

with status_col2:
    st.warning("AQI: Moderate")

with status_col3:
    st.success("Energy Grid: Healthy")
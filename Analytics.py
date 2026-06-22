import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Smart City Analytics Center")

st.markdown("""
### City-Wide Performance Dashboard

Analyze:

- 🚦 Traffic
- 🌫 Pollution
- 🚔 Crime
- ⚡ Energy
- 💧 Resources
""")

# =====================================
# KPI DASHBOARD
# =====================================

st.subheader("🏙 Executive KPI Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Traffic Index",
        "82%",
        "+5%"
    )

with col2:
    st.metric(
        "AQI",
        "145",
        "-8"
    )

with col3:
    st.metric(
        "Crime Rate",
        "Low",
        "-10%"
    )

with col4:
    st.metric(
        "Energy Usage",
        "78%",
        "+2%"
    )

st.markdown("---")

# =====================================
# TRAFFIC ANALYTICS
# =====================================

st.subheader("🚦 Traffic Analytics")

traffic_df = pd.DataFrame({
    "Month":[
        "Jan","Feb","Mar","Apr",
        "May","Jun"
    ],

    "Vehicles":[
        12000,
        15000,
        18000,
        21000,
        24000,
        26000
    ]
})

fig1 = px.line(
    traffic_df,
    x="Month",
    y="Vehicles",
    markers=True,
    title="Traffic Growth"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.markdown("---")

# =====================================
# POLLUTION ANALYTICS
# =====================================

st.subheader("🌫 Pollution Analytics")

pollution_df = pd.DataFrame({
    "Area":[
        "North",
        "South",
        "East",
        "West"
    ],

    "AQI":[
        120,
        180,
        95,
        160
    ]
})

fig2 = px.bar(
    pollution_df,
    x="Area",
    y="AQI",
    color="AQI",
    title="Area-Wise AQI"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.markdown("---")

# =====================================
# CRIME ANALYTICS
# =====================================

st.subheader("🚔 Crime Analytics")

crime_df = pd.DataFrame({
    "Area":[
        "North",
        "South",
        "East",
        "West"
    ],

    "Cases":[
        25,
        40,
        18,
        30
    ]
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

# =====================================
# ENERGY ANALYTICS
# =====================================

st.subheader("⚡ Energy Analytics")

energy_df = pd.DataFrame({
    "Month":[
        "Jan","Feb","Mar","Apr",
        "May","Jun"
    ],

    "Consumption":[
        420,
        450,
        470,
        500,
        520,
        560
    ]
})

fig4 = px.area(
    energy_df,
    x="Month",
    y="Consumption",
    title="Energy Consumption Trend"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

st.markdown("---")

# =====================================
# RESOURCE ANALYTICS
# =====================================

st.subheader("💧 Resource Utilization")

resource_df = pd.DataFrame({
    "Resource":[
        "Water",
        "Energy",
        "Traffic",
        "Waste"
    ],

    "Usage":[
        65,
        78,
        82,
        70
    ]
})

fig5 = px.bar(
    resource_df,
    x="Resource",
    y="Usage",
    color="Usage",
    title="Resource Usage"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

st.markdown("---")

# =====================================
# CITY PERFORMANCE SCORE
# =====================================

st.subheader("🏆 City Performance Score")

traffic_score = 82
pollution_score = 70
crime_score = 88
energy_score = 78
resource_score = 80

overall_score = round(
    (
        traffic_score +
        pollution_score +
        crime_score +
        energy_score +
        resource_score
    ) / 5,
    2
)

st.metric(
    "Overall Smart City Score",
    f"{overall_score}%"
)

if overall_score >= 80:
    st.success(
        "Excellent Smart City Performance"
    )

elif overall_score >= 60:
    st.warning(
        "Moderate Performance"
    )

else:
    st.error(
        "Improvement Required"
    )

st.markdown("---")

# =====================================
# EXECUTIVE SUMMARY
# =====================================

st.subheader("📋 Executive Summary")

st.info(
    """
    Traffic levels are increasing steadily.

    Air quality requires improvement in
    South and West zones.

    Crime remains under control with
    hotspot monitoring active.

    Energy consumption is stable.

    Resource utilization is within
    acceptable limits.
    """
)

st.success(
    "Smart City Analytics Engine Active"
)
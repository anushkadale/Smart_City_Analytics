import streamlit as st
import pandas as pd
import plotly.express as px

st.title("⚡ Smart Resource Optimization")

st.markdown("""
### AI-Powered Resource Management System

Optimize:

- ⚡ Energy Usage
- 💧 Water Distribution
- 🚦 Traffic Resources
- ♻ Waste Management
""")

# ==================================
# User Inputs
# ==================================

st.subheader("📥 Resource Inputs")

col1, col2 = st.columns(2)

with col1:

    energy_usage = st.slider(
        "Energy Usage (%)",
        0,
        100,
        75
    )

    water_usage = st.slider(
        "Water Usage (%)",
        0,
        100,
        65
    )

with col2:

    traffic_load = st.slider(
        "Traffic Load (%)",
        0,
        100,
        80
    )

    waste_level = st.slider(
        "Waste Processing (%)",
        0,
        100,
        70
    )

st.markdown("---")

# ==================================
# Optimization Score
# ==================================

score = (
    energy_usage +
    water_usage +
    traffic_load +
    waste_level
) / 4

optimization_score = round(
    100 - (score * 0.4),
    2
)

st.subheader("📊 Optimization Score")

st.metric(
    "City Optimization Score",
    f"{optimization_score}%"
)

st.markdown("---")

# ==================================
# Resource Visualization
# ==================================

resource_df = pd.DataFrame({
    "Resource":[
        "Energy",
        "Water",
        "Traffic",
        "Waste"
    ],

    "Usage":[
        energy_usage,
        water_usage,
        traffic_load,
        waste_level
    ]
})

fig = px.bar(
    resource_df,
    x="Resource",
    y="Usage",
    color="Usage",
    title="Resource Utilization"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

# ==================================
# AI Recommendations
# ==================================

st.subheader("🤖 AI Recommendations")

recommendations = []

if energy_usage > 80:
    recommendations.append(
        "Reduce peak-hour electricity consumption."
    )

if water_usage > 80:
    recommendations.append(
        "Improve water conservation programs."
    )

if traffic_load > 80:
    recommendations.append(
        "Increase public transport availability."
    )

if waste_level < 60:
    recommendations.append(
        "Improve waste collection frequency."
    )

if not recommendations:
    recommendations.append(
        "Resources are currently optimized."
    )

for rec in recommendations:
    st.info(rec)

st.markdown("---")

# ==================================
# Savings Prediction
# ==================================

st.subheader("💰 Predicted Savings")

energy_saving = max(
    0,
    (energy_usage - 60) * 50
)

water_saving = max(
    0,
    (water_usage - 60) * 30
)

traffic_saving = max(
    0,
    (traffic_load - 60) * 40
)

total_saving = (
    energy_saving +
    water_saving +
    traffic_saving
)

st.metric(
    "Estimated Monthly Savings",
    f"₹ {int(total_saving):,}"
)

st.markdown("---")

# ==================================
# Resource Status
# ==================================

st.subheader("🏙 Resource Health Status")

if optimization_score >= 75:
    st.success(
        "Excellent Resource Management"
    )

elif optimization_score >= 50:
    st.warning(
        "Moderate Optimization Required"
    )

else:
    st.error(
        "Critical Resource Optimization Needed"
    )

st.success(
    "Resource Optimization Engine Active"
)
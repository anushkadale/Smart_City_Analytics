import streamlit as st
import pandas as pd
import plotly.express as px

st.title("⚡ Energy Monitoring")

energy = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May"],
    "Consumption":[450,470,490,520,560]
})

fig = px.area(
    energy,
    x="Month",
    y="Consumption",
    title="Energy Consumption"
)

st.plotly_chart(fig, use_container_width=True)

st.metric(
    "Current Usage",
    "78%"
)
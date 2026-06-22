import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestRegressor
import numpy as np

st.title("🚦 Traffic Prediction System")

st.markdown("### AI-Powered Traffic Monitoring & Forecasting")

# Sample Dataset
traffic_data = pd.DataFrame({
    "Hour":[6,7,8,9,10,11,12,13,14,15,16,17,18,19,20],
    "Vehicle_Count":[120,180,450,520,400,350,300,280,260,320,500,600,650,500,400]
})

# Traffic Trend Chart
fig = px.line(
    traffic_data,
    x="Hour",
    y="Vehicle_Count",
    markers=True,
    title="Daily Traffic Flow"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

# Train Random Forest Model
X = traffic_data[["Hour"]]
y = traffic_data["Vehicle_Count"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

st.subheader("🔮 Traffic Prediction")

col1, col2 = st.columns(2)

with col1:
    selected_hour = st.slider(
        "Select Hour",
        0,
        23,
        12
    )

with col2:
    weather = st.selectbox(
        "Weather Condition",
        [
            "Clear",
            "Cloudy",
            "Rainy"
        ]
    )

prediction = model.predict(
    [[selected_hour]]
)[0]

if weather == "Rainy":
    prediction *= 0.8

elif weather == "Cloudy":
    prediction *= 0.9

prediction = int(prediction)

st.metric(
    "Predicted Vehicles",
    prediction
)

# Congestion Analysis
if prediction > 550:
    st.error("🔴 Heavy Traffic Expected")

elif prediction > 350:
    st.warning("🟡 Moderate Traffic")

else:
    st.success("🟢 Smooth Traffic")

st.markdown("---")

# Traffic Statistics
st.subheader("📊 Traffic Statistics")

col3, col4, col5 = st.columns(3)

with col3:
    st.metric(
        "Peak Traffic",
        traffic_data["Vehicle_Count"].max()
    )

with col4:
    st.metric(
        "Average Traffic",
        int(
            traffic_data["Vehicle_Count"].mean()
        )
    )

with col5:
    st.metric(
        "Minimum Traffic",
        traffic_data["Vehicle_Count"].min()
    )

st.markdown("---")

# Future Prediction
st.subheader("📈 Next 6 Hours Forecast")

future_hours = np.array(
    range(selected_hour, selected_hour + 6)
).reshape(-1,1)

future_predictions = model.predict(
    future_hours
)

forecast_df = pd.DataFrame({
    "Hour": range(
        selected_hour,
        selected_hour + 6
    ),
    "Predicted Traffic": future_predictions
})

forecast_fig = px.bar(
    forecast_df,
    x="Hour",
    y="Predicted Traffic",
    title="Upcoming Traffic Forecast"
)

st.plotly_chart(
    forecast_fig,
    use_container_width=True
)

st.success("Traffic AI Model Active")
import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestRegressor
import numpy as np

st.title("🌫️ Pollution Forecasting System")

st.markdown("### AI-Powered Air Quality Monitoring & Prediction")

# Sample AQI Dataset
pollution_data = pd.DataFrame({
    "Day":[1,2,3,4,5,6,7,8,9,10],
    "AQI":[120,130,125,140,150,145,160,170,165,180]
})

# AQI Trend Chart
fig = px.line(
    pollution_data,
    x="Day",
    y="AQI",
    markers=True,
    title="Air Quality Index Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

# Train AI Model
X = pollution_data[["Day"]]
y = pollution_data["AQI"]

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

st.subheader("🔮 AQI Forecast")

future_day = st.slider(
    "Select Future Day",
    1,
    20,
    11
)

prediction = model.predict(
    [[future_day]]
)[0]

prediction = int(prediction)

st.metric(
    "Predicted AQI",
    prediction
)

# AQI Status
if prediction <= 50:
    st.success("🟢 Good Air Quality")

elif prediction <= 100:
    st.info("🔵 Moderate Air Quality")

elif prediction <= 150:
    st.warning("🟡 Unhealthy for Sensitive Groups")

elif prediction <= 200:
    st.warning("🟠 Unhealthy")

else:
    st.error("🔴 Very Unhealthy")

st.markdown("---")

# Environmental Indicators
st.subheader("📊 Pollution Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "PM2.5",
        "82"
    )

with col2:
    st.metric(
        "PM10",
        "118"
    )

with col3:
    st.metric(
        "CO₂",
        "420 ppm"
    )

with col4:
    st.metric(
        "NO₂",
        "36 ppm"
    )

st.markdown("---")

# Future Forecast
st.subheader("📈 7-Day AQI Forecast")

future_days = np.array(
    range(future_day, future_day + 7)
).reshape(-1,1)

future_predictions = model.predict(
    future_days
)

forecast_df = pd.DataFrame({
    "Day": range(
        future_day,
        future_day + 7
    ),
    "Forecast AQI": future_predictions
})

forecast_fig = px.bar(
    forecast_df,
    x="Day",
    y="Forecast AQI",
    title="Upcoming AQI Forecast"
)

st.plotly_chart(
    forecast_fig,
    use_container_width=True
)

st.markdown("---")

# Recommendations
st.subheader("⚡ AI Recommendations")

recommendations = []

if prediction > 150:
    recommendations.append(
        "Limit outdoor activities"
    )

    recommendations.append(
        "Increase public transport usage"
    )

    recommendations.append(
        "Reduce industrial emissions"
    )

    recommendations.append(
        "Promote electric vehicles"
    )

elif prediction > 100:
    recommendations.append(
        "Monitor sensitive groups"
    )

    recommendations.append(
        "Encourage carpooling"
    )

else:
    recommendations.append(
        "Air quality is acceptable"
    )

for item in recommendations:
    st.info(item)

st.success("Pollution Forecasting AI Active")
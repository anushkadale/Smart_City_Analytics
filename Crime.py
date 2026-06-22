import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans

st.title("🚔 Crime Hotspot Detection")

st.markdown("""
### AI-Powered Crime Analytics & Safety Monitoring
""")

# Sample Crime Dataset
crime_data = pd.DataFrame({
    "Area": [
        "North Zone",
        "South Zone",
        "East Zone",
        "West Zone",
        "Central Zone",
        "Industrial Zone",
        "Airport Zone",
        "University Zone"
    ],

    "Latitude": [
        18.56,18.48,18.54,18.52,
        18.51,18.60,18.58,18.55
    ],

    "Longitude": [
        73.80,73.90,73.95,73.75,
        73.85,73.88,73.92,73.82
    ],

    "Crime_Count": [
        25,40,18,35,
        50,28,15,22
    ]
})

# Crime Overview
st.subheader("📊 Crime Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Crimes",
        crime_data["Crime_Count"].sum()
    )

with col2:
    st.metric(
        "Highest Area",
        crime_data.loc[
            crime_data["Crime_Count"].idxmax(),
            "Area"
        ]
    )

with col3:
    st.metric(
        "Average Crimes",
        round(
            crime_data["Crime_Count"].mean(),
            1
        )
    )

with col4:
    st.metric(
        "Safety Score",
        "88%"
    )

st.markdown("---")

# KMeans Clustering
X = crime_data[
    ["Latitude","Longitude"]
]

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

crime_data["Cluster"] = model.fit_predict(X)

st.subheader("🧠 Crime Hotspot Classification")

cluster_names = {
    0:"🟢 Low Risk",
    1:"🟡 Medium Risk",
    2:"🔴 High Risk"
}

crime_data["Risk"] = crime_data[
    "Cluster"
].map(cluster_names)

st.dataframe(
    crime_data[
        [
            "Area",
            "Crime_Count",
            "Risk"
        ]
    ],
    use_container_width=True
)

st.markdown("---")

# Crime Distribution Chart
st.subheader("📈 Crime Distribution")

fig1 = px.bar(
    crime_data,
    x="Area",
    y="Crime_Count",
    color="Crime_Count",
    title="Crime Cases by Area"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.markdown("---")

# Crime Risk Pie Chart
st.subheader("🥧 Crime Share Analysis")

fig2 = px.pie(
    crime_data,
    names="Area",
    values="Crime_Count",
    hole=0.5,
    title="Crime Percentage by Area"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.markdown("---")

# Hotspot Detection
st.subheader("🔥 Crime Hotspots")

high_crime = crime_data[
    crime_data["Crime_Count"] > 35
]

for _, row in high_crime.iterrows():

    st.error(
        f"{row['Area']} : "
        f"{row['Crime_Count']} cases"
    )

st.markdown("---")

# Safety Recommendations
st.subheader("⚡ AI Safety Recommendations")

recommendations = []

if crime_data["Crime_Count"].max() > 40:

    recommendations.append(
        "Increase police patrols in hotspot areas"
    )

    recommendations.append(
        "Install additional CCTV cameras"
    )

    recommendations.append(
        "Deploy smart surveillance systems"
    )

    recommendations.append(
        "Improve street lighting"
    )

for item in recommendations:
    st.info(item)

st.success(
    "Crime Hotspot Detection Model Active"
)
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.title("🗺 Smart City GIS Map")

st.markdown("""
### Interactive GIS Monitoring System

Monitor:

- 🚔 Crime Hotspots
- 🚦 Traffic Zones
- 🌫 Pollution Stations
- 📍 City Assets
""")

# Pune Sample Data

crime_data = pd.DataFrame({
    "Area":[
        "Shivajinagar",
        "Hinjewadi",
        "Kothrud",
        "Hadapsar",
        "Viman Nagar"
    ],

    "Latitude":[
        18.5308,
        18.5912,
        18.5074,
        18.4966,
        18.5679
    ],

    "Longitude":[
        73.8475,
        73.7389,
        73.8077,
        73.9419,
        73.9143
    ],

    "Crime":[
        50,
        30,
        20,
        45,
        25
    ]
})

pollution_data = pd.DataFrame({
    "Area":[
        "Shivajinagar",
        "Hinjewadi",
        "Kothrud",
        "Hadapsar"
    ],

    "Latitude":[
        18.5308,
        18.5912,
        18.5074,
        18.4966
    ],

    "Longitude":[
        73.8475,
        73.7389,
        73.8077,
        73.9419
    ],

    "AQI":[
        160,
        120,
        90,
        180
    ]
})

traffic_data = pd.DataFrame({
    "Area":[
        "Shivajinagar",
        "Hinjewadi",
        "Hadapsar"
    ],

    "Latitude":[
        18.5308,
        18.5912,
        18.4966
    ],

    "Longitude":[
        73.8475,
        73.7389,
        73.9419
    ],

    "Traffic":[
        700,
        900,
        650
    ]
})

# Map Center (Pune)

city_map = folium.Map(
    location=[18.5204, 73.8567],
    zoom_start=11
)

# Crime Layer

crime_group = folium.FeatureGroup(
    name="Crime Hotspots"
)

for _, row in crime_data.iterrows():

    folium.CircleMarker(
        location=[
            row["Latitude"],
            row["Longitude"]
        ],

        radius=8,

        popup=f"""
        Area: {row['Area']}
        Crime Cases: {row['Crime']}
        """,

        color="red",

        fill=True
    ).add_to(crime_group)

crime_group.add_to(city_map)

# Pollution Layer

pollution_group = folium.FeatureGroup(
    name="Pollution Stations"
)

for _, row in pollution_data.iterrows():

    folium.CircleMarker(
        location=[
            row["Latitude"],
            row["Longitude"]
        ],

        radius=8,

        popup=f"""
        Area: {row['Area']}
        AQI: {row['AQI']}
        """,

        color="orange",

        fill=True
    ).add_to(pollution_group)

pollution_group.add_to(city_map)

# Traffic Layer

traffic_group = folium.FeatureGroup(
    name="Traffic Zones"
)

for _, row in traffic_data.iterrows():

    folium.Marker(
        location=[
            row["Latitude"],
            row["Longitude"]
        ],

        popup=f"""
        Area: {row['Area']}
        Vehicles: {row['Traffic']}
        """,

        icon=folium.Icon(
            color="blue",
            icon="info-sign"
        )
    ).add_to(traffic_group)

traffic_group.add_to(city_map)

# Layer Control

folium.LayerControl().add_to(city_map)

# Display Map

st_folium(
    city_map,
    width=1200,
    height=600
)

st.markdown("---")

# Statistics

st.subheader("📊 GIS Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Crime Hotspots",
        len(crime_data)
    )

with col2:
    st.metric(
        "AQI Stations",
        len(pollution_data)
    )

with col3:
    st.metric(
        "Traffic Zones",
        len(traffic_data)
    )

st.success(
    "GIS Monitoring System Active"
)
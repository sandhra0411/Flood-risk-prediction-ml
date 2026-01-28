import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Flood Risk Prediction",
    page_icon="🌊",
    layout="centered"
)

st.markdown("""
<style>
body {
    background-color:#0e1117;
}
.block-container {
    padding-top: 1.5rem;
}
</style>
""", unsafe_allow_html=True)

model = joblib.load("flood_model.pkl")
scaler = joblib.load("scaler.pkl")
feature_columns = joblib.load("feature_columns.pkl")

SUBDIVISION_TERRAIN_MAP = {
    "Assam": ["Plain", "River Basin"],
    "Bihar": ["Plain", "River Basin"],
    "Kerala": ["Coastal", "Hilly", "River Basin"],
    "Tamil Nadu": ["Coastal", "Plain"],
    "Odisha": ["Coastal", "Plain"],
    "West Bengal": ["Coastal", "Plain", "River Basin"],
    "Maharashtra": ["Coastal", "Plain", "Hilly"]
}


st.markdown(
    "<h3 style='text-align:center;color:#4fc3f7;'>🌊 Flood Risk Prediction System</h3>",
    unsafe_allow_html=True
)
st.markdown("---")


st.sidebar.header("Location Details")

subdivision = st.sidebar.selectbox(
    "Subdivision",
    list(SUBDIVISION_TERRAIN_MAP.keys())
)

terrain = st.sidebar.selectbox(
    "Terrain Type",
    SUBDIVISION_TERRAIN_MAP[subdivision]
)

season = st.sidebar.selectbox(
    "Season",
    ["Pre-Monsoon", "Southwest Monsoon", "Post-Monsoon", "Northeast Monsoon"]
)

st.sidebar.header("🌧 Weather Parameters")

rainfall = st.sidebar.slider("Rainfall (mm)", 0.0, 600.0, 180.0)
rainfall_intensity = st.sidebar.slider("Rainfall Intensity", 0.0, 50.0, 18.0)
temperature = st.sidebar.slider("Temperature (°C)", 10.0, 45.0, 30.0)
humidity = st.sidebar.slider("Humidity (%)", 20.0, 100.0, 75.0)
wind_speed = st.sidebar.slider("Wind Speed (km/h)", 0.0, 50.0, 12.0)
pressure = st.sidebar.slider("Pressure (hPa)", 980.0, 1050.0, 1005.0)

input_df = pd.DataFrame(0, index=[0], columns=feature_columns)

input_df["Rainfall_mm"] = rainfall
input_df["Rainfall_Intensity"] = rainfall_intensity
input_df["Temperature_C"] = temperature
input_df["Humidity_pct"] = humidity
input_df["Wind_Speed_kmph"] = wind_speed
input_df["Pressure_hPa"] = pressure

if f"Subdivision_{subdivision}" in input_df.columns:
    input_df[f"Subdivision_{subdivision}"] = 1

if f"Season_{season}" in input_df.columns:
    input_df[f"Season_{season}"] = 1

if f"Terrain_Type_{terrain}" in input_df.columns:
    input_df[f"Terrain_Type_{terrain}"] = 1


terrain_weight = {
    "Plain": 1.0,
    "Coastal": 1.15,
    "River Basin": 1.3,
    "Hilly": 1.1
}
input_df["Rainfall_mm"] *= terrain_weight[terrain]


scaled_input = scaler.transform(input_df)
prediction = model.predict(scaled_input)[0]


risk_map = {
    0: ("No Risk", "🟢", "#2ecc71"),
    1: ("Low Risk", "🟡", "#f1c40f"),
    2: ("Moderate Risk", "🟠", "#e67e22"),
    3: ("High Risk", "🔴", "#e74c3c")
}

risk_label, emoji, color = risk_map[prediction]


st.markdown("🔍Prediction Result")

st.markdown(
    f"""
    <div style="
        background:{color};
        padding:12px;
        border-radius:8px;
        text-align:center;
        color:white;
        font-size:15px;
        font-weight:bold;">
        {emoji} Flood Risk Level: {risk_label}
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("📊 Weather Parameter")


fig, ax = plt.subplots(figsize=(3.5, 2))
features = ["Rainfall", "Intensity", "Temp", "Humidity", "Wind"]
values = [rainfall, rainfall_intensity, temperature, humidity, wind_speed]

colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
ax.bar(features, values, color=colors)
ax.set_title("Input Parameters", fontsize=9)
ax.tick_params(axis='both', labelsize=7)

st.pyplot(fig)

subdivision_coords = {
    "Kerala": {"lat": 10.8505, "lon": 76.2711},
    "Assam": {"lat": 26.2006, "lon": 92.9376},
    "Bihar": {"lat": 25.0961, "lon": 85.3131},
    "Odisha": {"lat": 20.9517, "lon": 85.0985},
    "West Bengal": {"lat": 22.9868, "lon": 87.8550},
    "Maharashtra": {"lat": 19.7515, "lon": 75.7139},
    "Tamil Nadu": {"lat": 11.1271, "lon": 78.6569}
}
risk_style = {
    0: ("No Risk", "green", 8),
    1: ("Low Risk", "yellow", 12),
    2: ("Moderate Risk", "orange", 16),
    3: ("High Risk", "red", 22)
}

risk_label, marker_color, marker_size = risk_style[prediction]
lat = subdivision_coords[subdivision]["lat"]
lon = subdivision_coords[subdivision]["lon"]

map_df = pd.DataFrame({
    "Subdivision": [subdivision],
    "Latitude": [lat],
    "Longitude": [lon],
    "Flood_Risk": [risk_label]
})
import plotly.express as px

st.markdown("📍Flood Hotspot Map")

map_fig = px.scatter_geo(
    map_df,
    lat="Latitude",
    lon="Longitude",
    color_discrete_sequence=[marker_color],
    size=[marker_size],
    hover_name="Subdivision",
    hover_data={"Flood_Risk": True},
    projection="natural earth"
)

map_fig.update_layout(
    geo=dict(
        scope="asia",
        center=dict(lat=22, lon=78),
        projection_scale=3.5,
        showland=True,
        landcolor="#0b1c2d",
        showcountries=True
    ),
    height=320,
    margin=dict(l=0, r=0, t=30, b=0),
    title=f"Flood Hotspot: {subdivision} ({risk_label})"
)

st.plotly_chart(map_fig, use_container_width=True)


st.markdown("---")
report_df = pd.DataFrame({
    "Feature":["Rainfall","Intensity","Temperature","Humidity","Wind","Pressure",
               "Subdivision","Season","Terrain"],
    "Value":[rainfall,rainfall_intensity,temperature,humidity,
             wind_speed,pressure,subdivision,season,terrain]
})

report_df["Predicted Flood Risk"] = risk_label

st.download_button(
    "📥 Download Prediction Report",
    report_df.to_csv(index=False),
    "flood_risk_report.csv",
    "text/csv"
)


st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:red;'>ML-based Flood Risk Prediction Using Multi Year Rainfall and Weather Data</p>",
    unsafe_allow_html=True
)
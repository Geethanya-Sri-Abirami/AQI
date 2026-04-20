import streamlit as st
import pandas as pd
import joblib
import folium

from folium.plugins import HeatMap
from streamlit_folium import st_folium

# Optional imports (safe)
try:
    import geocoder
except:
    geocoder = None

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=60000, key="refresh")
except:
    pass

# Paths
MODEL_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//models//aq_model.pkl"
DATA_PATH = r"C://Users//geeth//OneDrive//Desktop//Projects//AQI//data//processed//clean.csv"

# Load model & data
model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATA_PATH)

st.set_page_config(page_title="Air Quality Predictor", layout="wide")

st.title("Air Quality Prediction & Mapping")

# ---------------------------
# AQI COLOR FUNCTION
# ---------------------------
def get_aqi_color(aqi):
    if aqi <= 50:
        return "green"
    elif aqi <= 100:
        return "yellow"
    elif aqi <= 150:
        return "orange"
    elif aqi <= 200:
        return "red"
    else:
        return "purple"


# ---------------------------
# SIDEBAR INPUT
# ---------------------------
st.sidebar.header("Enter Location & Pollution Data")

lat = st.sidebar.number_input("Latitude", value=13.08)
lon = st.sidebar.number_input("Longitude", value=80.27)

# Auto-location
if st.sidebar.button("Use My Location"):
    if geocoder:
        g = geocoder.ip('me')
        if g.ok:
            lat, lon = g.latlng
            st.sidebar.success(f"Detected: {lat}, {lon}")
        else:
            st.sidebar.error("Location detection failed")
    else:
        st.sidebar.error("Geocoder not installed")

pm25 = st.sidebar.number_input("PM2.5", value=50.0)
pm10 = st.sidebar.number_input("PM10", value=60.0)
no2 = st.sidebar.number_input("NO2", value=10.0)
so2 = st.sidebar.number_input("SO2", value=5.0)
co = st.sidebar.number_input("CO", value=1.0)
o3 = st.sidebar.number_input("O3", value=20.0)
temp = st.sidebar.number_input("Temperature", value=30.0)
humidity = st.sidebar.number_input("Humidity", value=70.0)

# ---------------------------
# PREDICTION
# ---------------------------
if st.sidebar.button("Predict AQI"):

    input_df = pd.DataFrame([{
        "lat": lat,
        "lon": lon,
        "pm25": pm25,
        "pm10": pm10,
        "no2": no2,
        "so2": so2,
        "co": co,
        "o3": o3,
        "temp": temp,
        "humidity": humidity
    }])

    prediction = model.predict(input_df)[0]
    color = get_aqi_color(prediction)

    st.subheader("Predicted AQI")
    st.markdown(
        f"<h2 style='color:{color}'>AQI: {round(prediction, 2)}</h2>",
        unsafe_allow_html=True
    )

    # Download prediction
    result_df = input_df.copy()
    result_df["predicted_aqi"] = prediction

    csv_pred = result_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Prediction",
        data=csv_pred,
        file_name="prediction.csv",
        mime="text/csv",
    )

# ---------------------------
# MAP (Heatmap + Markers)
# ---------------------------
st.subheader("Air Quality Map")

m = folium.Map(location=[20, 78], zoom_start=5)

# Heatmap
HeatMap(df[["lat", "lon", "aqi"]].values.tolist()).add_to(m)

# Markers
for _, row in df.iterrows():
    color = get_aqi_color(row["aqi"])

    folium.CircleMarker(
        location=[row["lat"], row["lon"]],
        radius=6,
        popup=f"AQI: {row['aqi']}",
        color=color,
        fill=True,
        fill_color=color
    ).add_to(m)

st_folium(m, width=900, height=500)

# ---------------------------
# AQI TREND GRAPH
# ---------------------------
st.subheader("AQI Trend Over Time")

if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df_sorted = df.sort_values("timestamp")

    st.line_chart(df_sorted.set_index("timestamp")["aqi"])
else:
    st.warning("Timestamp data not available")

# ---------------------------
# AQI LEGEND
# ---------------------------
st.markdown("""
### AQI Legend
- 🟢 0–50: Good  
- 🟡 51–100: Moderate  
- 🟠 101–150: Unhealthy (Sensitive)  
- 🔴 151–200: Unhealthy  
- 🟣 201+: Hazardous  
""")

# ---------------------------
# DATA DOWNLOAD
# ---------------------------
st.subheader("Download Dataset")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Dataset as CSV",
    data=csv,
    file_name="aqi_data.csv",
    mime="text/csv",
)

# ---------------------------
# DATA PREVIEW
# ---------------------------
st.subheader("Dataset Preview")
st.dataframe(df)
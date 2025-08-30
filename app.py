import streamlit as st
import pickle
import numpy as np

# ----------------------------
# 1. Load Trained Model
# ----------------------------
with open("trained_model.sav", "rb") as f:
    dt1_model = pickle.load(f)

# ----------------------------
# 2. App Title
# ----------------------------
st.title("🌍 Air Quality Predictor using Decision Tree")
st.write("This app predicts the **Air Quality Index (AQI Bucket)** based on pollution levels.")

# ----------------------------
# 3. Input Features
# ----------------------------
pm25 = st.number_input("PM2.5 (Fine particles)", min_value=0.0, max_value=1000.0, value=50.0)
pm10 = st.number_input("PM10 (Larger particles)", min_value=0.0, max_value=1500.0, value=80.0)
no = st.number_input("NO (Nitric Oxide)", min_value=0.0, max_value=500.0, value=10.0)
no2 = st.number_input("NO2 (Nitrogen Dioxide)", min_value=0.0, max_value=500.0, value=30.0)
nox = st.number_input("NOx (Nitrogen Oxides)", min_value=0.0, max_value=500.0, value=40.0)
nh3 = st.number_input("NH3 (Ammonia)", min_value=0.0, max_value=500.0, value=20.0)
co = st.number_input("CO (Carbon Monoxide)", min_value=0.0, max_value=50.0, value=1.0)
so2 = st.number_input("SO2 (Sulfur Dioxide)", min_value=0.0, max_value=500.0, value=15.0)
o3 = st.number_input("O3 (Ozone)", min_value=0.0, max_value=500.0, value=40.0)
benzene = st.number_input("Benzene", min_value=0.0, max_value=100.0, value=5.0)
toluene = st.number_input("Toluene", min_value=0.0, max_value=100.0, value=5.0)
xylene = st.number_input("Xylene", min_value=0.0, max_value=100.0, value=5.0)
aqi = st.number_input("AQI (Air Quality Index)", min_value=0.0, max_value=1000.0, value=100.0)

# ----------------------------
# 4. Prediction
# ----------------------------
if st.button("🔮 Predict AQI Bucket"):
    # Ensure same order as training
    features = np.array([[pm25, pm10, no, no2, nox, nh3,
                          co, so2, o3, benzene, toluene, xylene, aqi]])
    
    prediction = dt1_model.predict(features)
    st.success(f"✅ Predicted Air Quality Bucket: **{prediction[0]}**")

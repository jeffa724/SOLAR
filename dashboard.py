import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('model.pkl', 'rb'))

st.title(" SolarCo Kenya — Energy Predictor")
st.write("Fill in the panel details to predict daily energy output.")

# Input form
temp      = st.slider("Temperature (°C)", 20.0, 40.0, 30.0)
sun       = st.slider("Sunlight Hours", 4.0, 10.0, 7.5)
cloud     = st.slider("Cloud Cover (%)", 0, 60, 15)
age       = st.slider("Panel Age (years)", 1, 10, 2)
panel     = st.selectbox("Panel Type", ["Monocrystalline", "Polycrystalline", "Thin-Film"])
location  = st.selectbox("Location", ["Nairobi", "Mombasa", "Kisumu"])
month     = st.selectbox("Month", list(range(1, 13)))

# Encode inputs
panel_map    = {"Monocrystalline": 2, "Polycrystalline": 1, "Thin-Film": 0}
location_map = {"Nairobi": 0, "Mombasa": 1, "Kisumu": 2}

if st.button("Predict Energy Output"):
    input_df = pd.DataFrame([{
        'temperature_c':   temp,
        'sunlight_hours':  sun,
        'cloud_cover_pct': cloud,
        'panel_age_years': age,
        'panel_type_code': panel_map[panel],
        'location_code':   location_map[location],
        'month':           month
    }])

    result = model.predict(input_df)[0]
    st.success(f"⚡ Predicted Output: **{result:.2f} kWh**")
    
    # Extra context
    revenue = result * 20
    st.info(f"💰 Estimated Revenue: **KES {revenue:,.0f}** (at KES 20/kWh)")
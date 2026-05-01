import streamlit as st
import requests

st.title("🏠 House Price Prediction")

st.write("Enter house details:")

# Inputs
area = st.slider("Area (sq ft)", 500, 5000, 2000)
bedrooms = st.slider("Bedrooms", 1, 5, 3)
bathrooms = st.slider("Bathrooms", 1, 3, 2)
age = st.slider("Age of Property", 0, 30, 5)
location = st.selectbox("Location", ["A", "B", "C"])

# Convert location
location_B = 1 if location == "B" else 0
location_C = 1 if location == "C" else 0

# Predict button
if st.button("Predict Price"):

    url = "http://127.0.0.1:8000/predict"

    payload = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "age": age,
        "location_B": location_B,
        "location_C": location_C
    }

    response = requests.post(url, json=payload)

    if response.status_code == 200:
        result = response.json()
        st.success(f"💰 Predicted Price: ₹ {result['predicted_price']}")
    else:
        st.error("Error connecting to API")
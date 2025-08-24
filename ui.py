import streamlit as st
import pickle
import numpy as np

# Load model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(page_title="CarDekho Price Predictor", layout="centered")

st.title("🚗 CarDekho Car Price Prediction")
st.markdown("### Enter car details to predict its **selling price**")

# --- Inputs ---
year = st.number_input("Year of Purchase", min_value=1990, max_value=2025, value=2015)
present_price = st.number_input("Present Price (in Lakhs)", min_value=0.0, value=5.0, step=0.1)
kms_driven = st.number_input("Kms Driven", min_value=0, value=30000, step=1000)

fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
owner = st.selectbox("Number of Previous Owners", [0, 1, 2, 3])

# --- Encode categorical features ---
fuel_petrol = 1 if fuel_type == "Petrol" else 0
fuel_diesel = 1 if fuel_type == "Diesel" else 0
fuel_cng = 1 if fuel_type == "CNG" else 0

seller_individual = 1 if seller_type == "Individual" else 0
trans_manual = 1 if transmission == "Manual" else 0

# NOTE: Adjust according to your training feature order
features = np.array([[year, present_price, kms_driven, fuel_petrol, fuel_diesel, seller_individual, trans_manual]])

# --- Prediction ---
if st.button("🔍 Predict Price"):
    prediction = model.predict(features)
    st.success(f"💰 Estimated Selling Price: {prediction[0]:.2f} Lakhs")

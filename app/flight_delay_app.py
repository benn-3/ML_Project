import streamlit as st
import pandas as pd
import joblib  # or pickle if you used that
from sklearn.preprocessing import StandardScaler

st.title("✈️ Flight Delay Prediction App")

# Upload CSV or input fields
uploaded_file = st.file_uploader("Upload flight data (CSV)", type=["csv"])

if uploaded_file:
    data = pd.read_csv(uploaded_file)
    st.write("### Uploaded Data Preview")
    st.write(data.head())

# Example input fields
st.subheader("Or enter flight details manually:")
airline = st.selectbox("Airline", ["AA", "DL", "UA", "WN", "B6"])
departure_hour = st.number_input("Departure Hour", min_value=0, max_value=23, value=10)
distance = st.number_input("Distance (miles)", min_value=0, value=500)

# Load model
model = joblib.load("model.pkl")  # replace with your model file

# Predict button
if st.button("Predict Delay"):
    input_data = pd.DataFrame({
        "Airline": [airline],
        "DepartureHour": [departure_hour],
        "Distance": [distance]
    })
    
    prediction = model.predict(input_data)
    st.success(f"Prediction: {'Delayed' if prediction[0]==1 else 'On Time'}")
    

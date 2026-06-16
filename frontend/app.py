import streamlit as st
import requests

st.set_page_config(
    page_title="Ride Fare Prediction",
    page_icon="🚕",
    layout="centered"
)

st.title("🚕 Ride Fare Prediction")

st.write(
    "Enter trip details and get the estimated fare."
)

distance = st.number_input(
    "Distance (km)",
    min_value=0.1,
    max_value=100.0,
    value=5.0
)

passenger_count = st.number_input(
    "Passenger Count",
    min_value=1,
    max_value=10,
    value=1
)

if st.button("Predict Fare"):

    payload = {
        "distance": distance,
        "passenger_count": passenger_count
    }

    try:

        response = requests.post(
            "http://backend:8000/prediction/",
            json=payload
        )

        if response.status_code == 200:

            fare = response.json()["predicted_fare"]

            st.metric(
                label="Predicted Fare",
                value=f"$ {fare:.2f}"
            )

        else:

            st.error(
                f"Prediction failed: {response.text}"
            )

    except Exception as e:

        st.error(
            f"Connection Error: {e}"
        )
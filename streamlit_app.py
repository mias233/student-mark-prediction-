import os

import requests
import streamlit as st

API_BASE_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(page_title="Student Pass Predictor", page_icon="🎓")
st.title("Student Pass Predictor")
st.write("Type the number of hours you studied to predict your outcome.")

study_hours = st.number_input(
    "Hours Studied",
    min_value=0.0,
    value=None,
    step=0.5,
    placeholder="Type study hours (e.g., 1, 2, 5)",
)

if st.button("Predict", type="primary"):
    if study_hours is None:
        st.warning("Please type the number of study hours before predicting.")
    else:
        try:
            response = requests.post(
                f"{API_BASE_URL}/predict",
                json={"study_hours": study_hours},
                timeout=5,
            )
            response.raise_for_status()
            data = response.json()
            prediction = data["prediction"]
            returned_hours = data["study_hours"]

            if prediction == "Pass":
                st.success(f"Prediction: **{prediction}** (Study Hours: {returned_hours})")
            elif prediction == "Needs Improvement":
                st.warning(f"Prediction: **{prediction}** (Study Hours: {returned_hours})")
            else:
                st.error(f"Prediction: **{prediction}** (Study Hours: {returned_hours})")

            st.json(data)
        except requests.exceptions.RequestException as exc:
            st.error(f"Failed to reach prediction API at {API_BASE_URL}/predict: {exc}")

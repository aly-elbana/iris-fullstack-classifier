import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000").rstrip("/")
PREDICT_ENDPOINT = f"{API_URL}/predict"

SPECIES_INFO = {
    "setosa": "Iris setosa",
    "versicolor": "Iris versicolor",
    "virginica": "Iris virginica",
}

st.set_page_config(page_title="Iris Classifier", page_icon="🌸", layout="centered")

st.title("Iris Species Classifier")
st.write(
    "Enter the four flower measurements in **centimetres** and the model will "
    "predict whether the iris is *setosa*, *versicolor* or *virginica*."
)

with st.form("measurements"):
    col1, col2 = st.columns(2)
    with col1:
        sepal_length = st.number_input(
            "Sepal length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1, format="%.1f"
        )
        petal_length = st.number_input(
            "Petal length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1, format="%.1f"
        )
    with col2:
        sepal_width = st.number_input(
            "Sepal width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1, format="%.1f"
        )
        petal_width = st.number_input(
            "Petal width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1, format="%.1f"
        )
    submitted = st.form_submit_button("Predict species", type="primary", use_container_width=True)

if submitted:
    # Order must match the API contract: sepal length, sepal width, petal length, petal width.
    payload = {"feature_array": [sepal_length, sepal_width, petal_length, petal_width]}
    try:
        response = requests.post(PREDICT_ENDPOINT, json=payload, timeout=10)
        response.raise_for_status()
        prediction = response.json()["prediction"]
    except requests.exceptions.ConnectionError:
        st.error(f"Could not reach the API at `{API_URL}`. Is the `api` service running?")
    except requests.exceptions.HTTPError:
        st.error(f"The API returned an error ({response.status_code}): {response.text}")
    except (requests.exceptions.RequestException, KeyError, ValueError) as exc:
        st.error(f"Unexpected response from the API: {exc}")
    else:
        species = prediction.get("class_name", "unknown")
        # The API currently returns the key "class_id " (with a trailing space).
        class_id = prediction.get("class_id", prediction.get("class_id "))
        st.success(f"Predicted species: **{SPECIES_INFO.get(species, species)}**")
        st.caption(f"Class ID: {class_id}")
        with st.expander("Request and response"):
            st.json({"request": payload, "response": response.json()})

st.divider()
st.caption(f"API endpoint: `{PREDICT_ENDPOINT}`")

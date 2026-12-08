
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("iris_knn_model.pkl")

# Species mapping
species_mapping = {
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
}

# Page configuration
st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸",
    layout="centered"
)

# Application title
st.title("🌸 Iris Flower Classification")
st.write(
    "Enter the flower measurements below "
    "to predict its Iris species."
)

# User inputs
sepal_length = st.number_input(
    "Sepal Length (cm)", min_value=0.0, value=5.1
)

sepal_width = st.number_input(
    "Sepal Width (cm)", min_value=0.0, value=3.5
)

petal_length = st.number_input(
    "Petal Length (cm)", min_value=0.0, value=1.4
)

petal_width = st.number_input(
    "Petal Width (cm)", min_value=0.0, value=0.2
)

# Prediction button
if st.button("Predict Iris Species"):

    new_data = pd.DataFrame(
        [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]],
        columns=[
            "sepal length (cm)",
            "sepal width (cm)",
            "petal length (cm)",
            "petal width (cm)"
        ]
    )

    prediction = model.predict(new_data)[0]

    predicted_species = species_mapping[prediction]

    st.success(
        f"Predicted Iris Species: {predicted_species}"
    )

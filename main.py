import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('Heart_model.pkl', 'rb'))

st.title("❤️ Heart Disease Prediction")
st.image("image.jpg")
st.write("Enter the patient's information below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=120, value=50)

sex = st.selectbox("Sex", [0, 1])
cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])

trestbps = st.number_input("Resting Blood Pressure (trestbps)", value=120)

chol = st.number_input("Cholesterol (chol)", value=200)

fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (fbs)", [0, 1])

restecg = st.selectbox("Resting ECG Results (restecg)", [0, 1, 2])

thalach = st.number_input("Maximum Heart Rate Achieved (thalach)", value=150)

exang = st.selectbox("Exercise Induced Angina (exang)", [0, 1])

oldpeak = st.number_input("ST Depression (oldpeak)", value=1.0)

slope = st.selectbox("Slope", [0, 1, 2])

ca = st.selectbox("Number of Major Vessels (ca)", [0, 1, 2, 3, 4])

thal = st.selectbox("Thal", [0, 1, 2, 3])

# Predict button
if st.button("Predict"):

    features = np.array([
        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal
    ]).reshape(1, -1)

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("⚠️ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease Detected")
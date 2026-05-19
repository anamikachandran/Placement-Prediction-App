import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("random_forest_model.pkl")

st.set_page_config(page_title="Placement Prediction App", layout="centered")
st.title("🎓 Placement Prediction App")

st.markdown("Fill the student's details:")

# Input fields
cgpa = st.slider("CGPA", 0.0, 10.0, 7.0)
internships = st.number_input("Number of Internships", 0, 10, 1)
projects = st.number_input("Number of Projects", 0, 10, 1)
certs = st.number_input("Workshops/Certifications", 0, 10, 1)
aptitude = st.slider("Aptitude Test Score", 0, 100, 60)
softskills = st.slider("Soft Skills Rating", 1.0, 5.0, 3.0)
ssc = st.slider("SSC Marks (%)", 0, 100, 70)
hsc = st.slider("HSC Marks (%)", 0, 100, 70)
eca = st.selectbox("Extracurricular Activities", ["Yes", "No"])
training = st.selectbox("Placement Training Attended", ["Yes", "No"])

# Map categorical inputs
eca_val = 1 if eca == "Yes" else 0
training_val = 1 if training == "Yes" else 0

# Predict
if st.button("Predict Placement Status"):
    input_data = np.array([[cgpa, internships, projects, certs, aptitude,
                            softskills, ssc, hsc, eca_val, training_val]])
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ The student is likely to be placed.")
    else:
        st.error("❌ The student is unlikely to be placed.")


import streamlit as st

# Page settings
st.set_page_config(page_title="BMI Calculator", page_icon="⚕️", layout="centered")

st.title("⚕️ BMI Calculator")
st.write("Use this tool to calculate your Body Mass Index based on weight and height.")

# ---------------------------
# INPUT FIELDS
# ---------------------------

name = st.text_input("Enter your name")

weight = st.number_input("Weight (in pounds)", min_value=1, max_value=700, step=1)

col1, col2 = st.columns(2)

with col1:
    height_feet = st.number_input("Height (feet)", min_value=1, max_value=8, step=1)

with col2:
    height_inches = st.number_input("Height (inches)", min_value=0, max_value=11, step=1)

# ---------------------------
# BMI CALCULATION
# ---------------------------

if st.button("Calculate BMI"):
    total_height_inches = height_feet * 12 + height_inches

    bmi = (weight * 703) / (total_height_inches ** 2)
    bmi_rounded = round(bmi, 1)

    st.subheader(f"Your BMI: **{bmi_rounded}**")

    # Determine category & risk
    if bmi < 18.5:
        category = "Underweight"
        risk = "Minimal"
        color = "blue"
    elif bmi <= 24.9:
        category = "Normal Weight"
        risk = "Minimal"
        color = "green"
    elif bmi <= 29.9:
        category = "Overweight"
        risk = "Increased"
        color = "orange"
    elif bmi <= 34.9:
        category = "Obese"
        risk = "High"
        color = "red"
    elif bmi <= 39.9:
        category = "Severely Obese"
        risk = "Very High"
        color = "darkred"
    else:
        category = "Morbidly Obese"
        risk = "Extremely High"
        color = "maroon"

    st.markdown(f"### **Category:** <span style='color:{color}'>{category}</span>", unsafe_allow_html=True)
    st.info(f"**Health Risk:** {risk}")

# ---------------------------
# TABLE (like the hospital website)
# ---------------------------

st.write("### BMI Classification Table")
st.table({
    "BMI Range": ["Under 18.5", "18.5 – 24.9", "25 – 29.9", "30 – 34.9", "35 – 39.9", "40 and above"],
    "Classification": ["Underweight", "Normal Weight", "Overweight", "Obese", "Severely Obese", "Morbidly Obese"]
})

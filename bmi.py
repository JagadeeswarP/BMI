import streamlit as st

st.title("BMI Calculator")

# Weight input
weight = st.number_input("Enter your weight (kg):", min_value=0.0, format="%.2f")

# Height unit selection
height_unit = st.radio("Select your height unit:", ['Centimeters', 'Meters', 'Feet'])

# Height input based on unit
if height_unit == 'Feet':
    feet = st.number_input("Enter height (feet):", min_value=0, step=1)
    inches = st.number_input("Enter height (inches):", min_value=0, max_value=11, step=1)
    height_m = ((feet * 12) + inches) * 0.0254  # Convert total inches to meters
else:
    height = st.number_input(f"Enter your height ({height_unit.lower()}):", min_value=0.0, format="%.2f")
    if height_unit == 'Centimeters':
        height_m = height / 100
    else:  # Meters
        height_m = height

# Calculate BMI on button click
if st.button("Calculate BMI"):
    try:
        if height_m <= 0:
            st.error("Height must be greater than zero.")
        elif weight <= 0:
            st.error("Weight must be greater than zero.")
        else:
            bmi = weight / (height_m ** 2)
            st.success(f"Your BMI is {bmi:.2f}")

            # BMI classification
            if bmi < 16:
                st.error("You are Extremely Underweight")
            elif 16 <= bmi < 18.5:
                st.warning("You are Underweight")
            elif 18.5 <= bmi < 25:
                st.success("You are Healthy")
            elif 25 <= bmi < 30:
                st.warning("You are Overweight")
            else:
                st.error("You are Extremely Overweight")
    except Exception as e:
        st.error(f"An error occurred: {e}")

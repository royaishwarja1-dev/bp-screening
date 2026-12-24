import streamlit as st
from datetime import date



st.title ("Blood Pressure Screening")
st.write ("Organized by Revive 313")
st.write ("Screening is Completely FREE!")


name = st.text_input ("What is the patient's name? ")
top = st. number_input ("What is the top Blood Pressure ", min_value = 0, step = 1, value = None, placeholder = "Example: 120")
bottom = st. number_input ("What is the bottom Blood Pressure ", min_value = 0, step = 1, value = None, placeholder = "Example: 80")

if st.button("Check"):
    if name == "":
        st.error("Please enter a name")
    elif top is None or top == 0:
        st.error("Please enter a valid number for top BP")
    elif bottom is None or bottom == 0:
        st.error ("Please enter a valid number for bottom BP")
    else:
        if top > 180 or bottom > 120:
            label = "Severe"
        elif top >= 140 or bottom >= 90:
            label = "Stage 2 High"
        elif top >= 130 or bottom >= 80:
            label = "Stage 1 High"
        elif top >= 120 :
            label = "Elevated"
        elif top < 90 or bottom < 60:
            label = "Low"
        else:
            label = "Normal" 
        with open("BloodPressureData.csv", "a") as file:
            file.write (f"{date.today()},{name},{top},{bottom},{label}\n")
        st.info(f"Results: {label}")


if st.button("Show counts"):
    severe = 0
    normal = 0
    stage2 = 0
    stage1 = 0
    elevated = 0
    low = 0

    with open("BloodPressureData.csv", "r") as file:
        for line in file:
            parts = line.strip().split(",")
            if parts[-1] == "Normal":
                normal = normal + 1
            elif parts[-1] == "Severe":
                severe = severe + 1
            elif parts[-1] == "Stage 2 High":
                stage2 = stage2 + 1
            elif parts[-1] == "Stage 1 High":
                stage1 = stage1 + 1
            elif parts[-1] == "Elevated":
                elevated = elevated + 1
            elif parts[-1] == "Low":
                low = low + 1
            
    st.write (f"Severe BP:", severe)
    st.write (f"Stage 2 High BP:", stage2)
    st.write (f"Stage 1 High BP:", stage1)
    st.write (f"Elevated BP:", elevated)
    st.write (f"Normal BP:", normal)
    st.write (f"Low BP:", low)


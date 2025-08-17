import streamlit as st

# CPCB Breakpoints for AQI (India)
pollutant_breakpoints = {
    "PM2.5 (µg/m³)": [
        (0, 30, 0, 50),
        (31, 60, 51, 100),
        (61, 90, 101, 200),
        (91, 120, 201, 300),
        (121, 250, 301, 400),
        (251, 500, 401, 500)
    ],
    "PM10 (µg/m³)": [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 250, 101, 200),
        (251, 350, 201, 300),
        (351, 430, 301, 400),
        (431, 600, 401, 500)
    ],
    "NO2 (µg/m³)": [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 180, 101, 200),
        (181, 280, 201, 300),
        (281, 400, 301, 400),
        (401, 1000, 401, 500)
    ],
    "SO2 (µg/m³)": [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 380, 101, 200),
        (381, 800, 201, 300),
        (801, 1600, 301, 400),
        (1601, 2000, 401, 500)
    ],
    "CO (mg/m³)": [
        (0, 1, 0, 50),
        (1.1, 2, 51, 100),
        (2.1, 10, 101, 200),
        (10.1, 17, 201, 300),
        (17.1, 34, 301, 400),
        (34.1, 50, 401, 500)
    ],
    "O3 (µg/m³)": [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 168, 101, 200),
        (169, 208, 201, 300),
        (209, 748, 301, 400),
        (749, 1000, 401, 500)
    ],
    "NH3 (µg/m³)": [
        (0, 200, 0, 50),
        (201, 400, 51, 100),
        (401, 800, 101, 200),
        (801, 1200, 201, 300),
        (1201, 1800, 301, 400),
        (1801, 2000, 401, 500)
    ],
    "Pb (µg/m³)": [
        (0, 0.5, 0, 50),
        (0.5, 1, 51, 100),
        (1.1, 2, 101, 200),
        (2.1, 3, 201, 300),
        (3.1, 3.5, 301, 400),
        (3.6, 5, 401, 500)
    ]
}

# AQI Categories (CPCB)
aqi_categories = [
    (0, 50, "Good", "Green"),
    (51, 100, "Satisfactory", "Light Green"),
    (101, 200, "Moderate", "Yellow"),
    (201, 300, "Poor", "Orange"),
    (301, 400, "Very Poor", "Red"),
    (401, 500, "Severe", "Maroon")
]

# Function to calculate sub-index
def calculate_sub_index(concentration, breakpoints):
    for bp_low, bp_high, i_low, i_high in breakpoints:
        if bp_low <= concentration <= bp_high:
            return ((i_high - i_low) / (bp_high - bp_low)) * (concentration - bp_low) + i_low
    return None

# Function to classify AQI
def classify_aqi(aqi):
    for low, high, category, color in aqi_categories:
        if low <= aqi <= high:
            return category, color
    return "Out of Range", "Black"

# Streamlit App
st.title("🌍 Indian AQI Calculator (CPCB Guidelines)")
st.markdown("Enter pollutant concentrations for a specific day:")

# Pollutant inputs
pollutant_inputs = {}
for pollutant in pollutant_breakpoints.keys():
    pollutant_inputs[pollutant] = st.number_input(f"{pollutant} concentration", min_value=0.0, step=0.1)

if st.button("Calculate AQI"):
    sub_indices = {}
    for pollutant, value in pollutant_inputs.items():
        if value > 0:
            sub_index = calculate_sub_index(value, pollutant_breakpoints[pollutant])
            if sub_index is not None:
                sub_indices[pollutant] = round(sub_index, 2)

    if sub_indices:
        # Final AQI = Maximum Sub-Index
        final_aqi = max(sub_indices.values())
        category, color = classify_aqi(final_aqi)

        st.subheader("📊 AQI Results")
        st.write("**Sub-Indices:**", sub_indices)
        st.write(f"**Final AQI:** {final_aqi}")
        st.write(f"**Category:** {category}")
        st.markdown(f"<div style='background-color:{color};padding:10px;border-radius:10px'>"
                    f"<h3 style='color:white;text-align:center;'>{category}</h3></div>", unsafe_allow_html=True)
    else:
        st.error("Please enter at least one pollutant concentration.")
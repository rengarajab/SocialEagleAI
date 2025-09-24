import streamlit as st

# Conversion factors and functions
conversion_data = {
    "Length": {
        "meter": {"kilometer": 0.001, "centimeter": 100, "inch": 39.3701, "foot": 3.28084},
        "kilometer": {"meter": 1000, "centimeter": 100000, "inch": 39370.1, "foot": 3280.84},
        "centimeter": {"meter": 0.01, "kilometer": 0.00001, "inch": 0.393701, "foot": 0.0328084},
        "inch": {"meter": 0.0254, "kilometer": 0.0000254, "centimeter": 2.54, "foot": 0.0833333},
        "foot": {"meter": 0.3048, "kilometer": 0.0003048, "centimeter": 30.48, "inch": 12}
    },
    "Weight": {
        "kilogram": {"gram": 1000},
        "gram": {"kilogram": 0.001}
    },
    "Temperature": {
        "Celsius": {"Fahrenheit": lambda c: c * 9/5 + 32},
        "Fahrenheit": {"Celsius": lambda f: (f - 32) * 5/9}
    },
    "Volume": {
        "liter": {"milliliter": 1000},
        "milliliter": {"liter": 0.001}
    },
    "Area": {
        "square foot": {
            "square meter": 0.092903,
            "cent": 0.00229568,
            "acre": 2.29568e-5,
            "ground": 1 / 2400
        },
        "square meter": {
            "square foot": 10.7639,
            "cent": 0.02471,
            "acre": 0.000247105,
            "ground": 10.7639 / 2400
        },
        "cent": {
            "square foot": 435.6,
            "square meter": 40.4686,
            "acre": 0.01,
            "ground": 435.6 / 2400
        },
        "acre": {
            "square foot": 43560,
            "square meter": 4046.86,
            "cent": 100,
            "ground": 43560 / 2400
        },
        "ground": {
            "square foot": 2400,
            "square meter": 2400 * 0.092903,
            "cent": 2400 / 435.6,
            "acre": 2400 / 43560
        }
    },
    "Time": {
        "second": {"minute": 1/60, "hour": 1/3600, "day": 1/86400, "week": 1/604800, "month": 1/2.628e6, "year": 1/3.154e7},
        "minute": {"second": 60, "hour": 1/60, "day": 1/1440, "week": 1/10080, "month": 1/43800, "year": 1/525600},
        "hour": {"second": 3600, "minute": 60, "day": 1/24, "week": 1/168, "month": 1/730, "year": 1/8760},
        "day": {"second": 86400, "minute": 1440, "hour": 24, "week": 1/7, "month": 1/30.44, "year": 1/365},
        "week": {"second": 604800, "minute": 10080, "hour": 168, "day": 7, "month": 1/4.345, "year": 1/52.143},
        "month": {"second": 2.628e6, "minute": 43800, "hour": 730, "day": 30.44, "week": 4.345, "year": 1/12},
        "year": {"second": 3.154e7, "minute": 525600, "hour": 8760, "day": 365, "week": 52.143, "month": 12}
    }
}

# App layout
st.set_page_config(page_title="Universal Unit Converter", layout="centered")

# App content
st.title("🔄 Universal Unit Converter")

# First row: Category and Value
col1, col2 = st.columns(2)
with col1:
    category = st.selectbox("Choose a category:", list(conversion_data.keys()))
with col2:
    input_value = st.number_input("Enter value:", min_value=0.0, format="%.4f")

# Second row: From and To units
units = list(conversion_data[category].keys())
col3, col4 = st.columns(2)
with col3:
    from_unit = st.selectbox("From unit:", units)
with col4:
    to_unit = st.selectbox("To unit:", list(conversion_data[category][from_unit].keys()))

# Conversion logic
conversion = conversion_data[category][from_unit][to_unit]
if callable(conversion):
    result = conversion(input_value)
else:
    result = input_value * conversion

# Display result
st.markdown("---")
st.metric(label=f"{input_value} {from_unit} =", value=f"{result:.4f} {to_unit}")
if not callable(conversion):
    st.caption(f"💡 1 {from_unit} = {conversion} {to_unit}")

# Footer
st.markdown("---")
st.write("Made with ❤️ using Streamlit")

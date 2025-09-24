# bmi_top_semicircle.py
import streamlit as st
import numpy as np
import math
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(page_title="BMI Calculator", layout="centered")
st.title("⚖️ BMI Calculator")

# ----------------- helpers -----------------
def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    h_m = height_cm / 100.0
    return weight_kg / (h_m * h_m)

def healthy_weight_range(height_cm: float):
    h_m = height_cm / 100.0
    return (18.5 * h_m * h_m, 24.9 * h_m * h_m)

def save_result_txt(name, age, gender, height_cm, weight_kg, bmi, category):
    fname = "bmi_result.txt"
    with open(fname, "w") as f:
        f.write(f"Name: {name}\nAge: {age}\nGender: {gender}\n")
        f.write(f"Height: {height_cm} cm\nWeight: {weight_kg} kg\n")
        f.write(f"BMI: {bmi:.2f} ({category})\n")
    return fname

# ----------------- gauge builder -----------------
def build_top_semicircle_gauge(bmi_value: float):
    """
    Draw a top semicircle donut with 4 static colored segments and a pivoting needle.
    Uses polar coordinates (Scatterpolar) to construct donut segments and the needle.
    """
    # categories defined on scale 0..40
    categories = [
        {"label": "Underweight", "min": 0, "max": 18.5, "color": "#FF6B6B"},
        {"label": "Normal",      "min": 18.5, "max": 25,  "color": "#4CAF50"},
        {"label": "Overweight",  "min": 25,  "max": 30,  "color": "#FFEB3B"},
        {"label": "Obesity",     "min": 30,  "max": 40,  "color": "#E53935"},
    ]

    # map value-range (0..40) to angle-range (180..0) -- left to right on top semicircle
    def val_to_angle(v):
        v_clamped = max(0.0, min(40.0, v))
        return 180.0 - (v_clamped / 40.0) * 180.0

    # create figure
    fig = go.Figure()
    outer_r = 1.0
    inner_r = 0.6
    points = 120  # smoothness

    # Build donut segments as filled polygons using Scatterpolar
    for cat in categories:
        start_angle = val_to_angle(cat["min"])  # degrees
        end_angle   = val_to_angle(cat["max"])  # degrees
        # generate outer arc from start->end (decreasing angle)
        theta_outer = np.linspace(start_angle, end_angle, points)
        r_outer = np.full_like(theta_outer, outer_r)
        # generate inner arc from end->start to close polygon
        theta_inner = np.linspace(end_angle, start_angle, points)
        r_inner = np.full_like(theta_inner, inner_r)
        theta = np.concatenate([theta_outer, theta_inner])
        r = np.concatenate([r_outer, r_inner])
        fig.add_trace(go.Scatterpolar(
            r = r,
            theta = theta,
            mode = 'lines',
            fill = 'toself',
            fillcolor = cat["color"],
            line = dict(color=cat["color"]),
            hoverinfo = "none",
            showlegend=False
        ))

    # Add labels placed at mid-angle above each segment
    label_r = (outer_r + inner_r) / 2.0 + 0.08
    for cat in categories:
        mid_val = (cat["min"] + cat["max"]) / 2.0
        mid_angle = val_to_angle(mid_val)
        fig.add_trace(go.Scatterpolar(
            r = [label_r],
            theta = [mid_angle],
            mode = "text",
            text = [cat["label"]],
            textfont = dict(size=12, color="black"),
            hoverinfo="none",
            showlegend=False
        ))

    # Draw needle
    theta_needle = val_to_angle(bmi_value)
    r_needle = [0, outer_r * 0.92]  # from center to near outer rim
    theta_needle_arr = [theta_needle, theta_needle]
    fig.add_trace(go.Scatterpolar(
        r = r_needle,
        theta = theta_needle_arr,
        mode = "lines+markers",
        line = dict(color="black", width=4),
        marker = dict(size=8, color="black"),
        hoverinfo="none",
        showlegend=False
    ))

    # central pivot dot (slightly larger)
    fig.add_trace(go.Scatterpolar(
        r=[0.03],
        theta=[0],
        mode="markers",
        marker=dict(size=16, color="black"),
        hoverinfo="none",
        showlegend=False
    ))

    # layout: hide grid and show only top half nicely
    fig.update_layout(
        polar = dict(
            sector = [0, 180],  # show only top semicircle (0->180)
            radialaxis = dict(range=[0, 1.2], visible=False),
            angularaxis = dict(showticklabels=False, ticks='', showgrid=False)
        ),
        showlegend=False,
        margin=dict(l=20, r=20, t=30, b=0),
        height=420,
        paper_bgcolor="white"
    )

    # annotation for BMI center below semicircle
    fig.add_annotation(
        text=f"<b>BMI = {bmi_value:.1f}</b>",
        xref="paper", yref="paper",
        x=0.5, y=0.22, showarrow=False, font=dict(size=20)
    )

    return fig

# ----------------- Streamlit UI -----------------
with st.form("bmi_form"):
    name = st.text_input("Name", value="xxxxxxx")
    age_text = st.text_input("Age", value="25")        # age as textbox
    gender = st.selectbox("Gender", ["Male", "Female", "Transgender"])
    height_cm = st.number_input("Height (cm)", min_value=30.0, max_value=250.0, value=170.0, step=0.1)
    weight_kg = st.number_input("Weight (kg)", min_value=2.0, max_value=300.0, value=65.0, step=0.1)

    col1, col2 = st.columns(2)
    calc = col1.form_submit_button("Calculate")
    clear = col2.form_submit_button("Clear")

if clear:
    #st.experimental_rerun()
    st.rerun()

if calc:
    # validate name and age
    if not name.strip():
        st.warning("Please enter Name")
        st.stop()

    try:
        age = int(age_text)
        if age < 2 or age > 120:
            st.error("Age must be between 2 and 120")
            st.stop()
    except Exception:
        st.error("Please enter a valid integer Age")
        st.stop()

    bmi = calculate_bmi(weight_kg, height_cm)
    # category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obesity"

    st.markdown("## Result")
    st.markdown(f"**BMI = {bmi:.1f} kg/m²  ({category})**")

    # Gauge
    fig = build_top_semicircle_gauge(bmi)
    st.plotly_chart(fig, use_container_width=True)

    # extra details
    healthy_min, healthy_max = healthy_weight_range(height_cm)
    lose_text = ""
    if bmi > 25:
        # how many kg to reach BMI 25 (use target 25)
        target_weight = 25 * (height_cm / 100.0) ** 2
        lose_text = f"- Lose {weight_kg - target_weight:.1f} kg to reach BMI 25.\n"
    st.markdown(
        f"""
        - **Healthy BMI range:** 18.5 – 24.9  
        - **Healthy weight for your height:** {healthy_min:.1f} – {healthy_max:.1f} kg  
        {lose_text}
        - **BMI Prime:** {bmi / 25:.2f}  
        - **Ponderal Index:** {weight_kg / ((height_cm / 100.0) ** 3):.1f} kg/m³
        """
    )

    # save result text file
    fname = save_result_txt(name, age, gender, height_cm, weight_kg, bmi, category)
    st.success(f"Result saved to `{fname}`")

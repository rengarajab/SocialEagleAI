import streamlit as st
import pandas as pd

st.title("📊 Student Marks Visualizer")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview:", df)
    st.bar_chart(df.set_index(df.columns[0]))

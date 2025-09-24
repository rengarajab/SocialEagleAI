import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dinner Expense Splitter", page_icon="🍽️", layout="centered")

st.title("🍽️ Dinner Expense Splitter")
#st.write("Split expenses fairly among friends!")

# --- Function to clear form ---
def clear_form():
    for key in st.session_state.keys():
        del st.session_state[key]

# Input: number of persons
num_persons = st.number_input("Enter number of persons", min_value=1, step=1, key="num_persons")

# Input: total amount
total_amount = st.number_input("Enter total bill amount (₹)", min_value=0.0, step=100.0, key="total_amount")

# Optional: add each person's contribution
st.subheader("Person's Name & Contribution")
persons_data = []

for i in range(num_persons):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input(f"Name of Person {i+1}", key=f"name_{i}")
    with col2:
        contribution = st.number_input(f"Contribution by {st.session_state.get(f'name_{i}', f'Person {i+1}')} (₹)", 
                                       min_value=0.0, step=50.0, key=f"contri_{i}")
    persons_data.append({"Name": name if name else f"Person {i+1}", "Contribution": contribution})

# Buttons
colA, colB = st.columns(2)
with colA:
    calculate = st.button("Calculate Split")
with colB:
    clear = st.button("Clear Form", on_click=clear_form)

# Process calculation
if calculate:
    df = pd.DataFrame(persons_data)
    
    if total_amount == 0:
        total_amount = df["Contribution"].sum()
    
    equal_share = total_amount / num_persons
    
    df["Balance"] = df["Contribution"] - equal_share  # +ve → should get, -ve → should pay
    
    st.subheader("💰 Settlement Summary")
    st.dataframe(df)

    st.write("### 📊 Settlement Instructions:")
    for _, row in df.iterrows():
        if row["Balance"] < 0:
            st.write(f"👉 {row['Name']} should PAY ₹{abs(row['Balance']):.2f}")
        elif row["Balance"] > 0:
            st.write(f"✅ {row['Name']} should RECEIVE ₹{row['Balance']:.2f}")
        else:
            st.write(f"👌 {row['Name']} is settled already.")

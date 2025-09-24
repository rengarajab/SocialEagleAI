import streamlit as st

st.title("🎉 Greetings 🎉")

# Create a form
with st.form("greeting_form"):
    name = st.text_input("Name")
    age = st.slider("Age Please", min_value=1, max_value=100, value=30)
    
    # Submit button
    submitted = st.form_submit_button("Submit")

# Show result after submission
if submitted:
    if not name:
        st.warning('Please enter your Name')
    else:
        st.success(f"Helloooo {name}! 👋 How are you doing ? Great, You are {age} years old. 🎂")
        


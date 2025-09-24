import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os

# ---------------------------
# File to save workout data
# ---------------------------
DATA_FILE = "workout_log.csv"

# ---------------------------
# Load & Save Helpers
# ---------------------------
def load_data():
    """Read the CSV and ensure Date is a proper datetime.date."""
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        if "Date" in df.columns:
            df["Date"] = pd.to_datetime(df["Date"], format="mixed", errors="coerce").dt.date
        return df
    else:
        return pd.DataFrame(columns=["Date", "Exercise", "Sets", "Reps", "Weight"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# ---------------------------
# Streamlit App
# ---------------------------
st.title("🏋️ Gym Workout Logger")

# Load data
data = load_data()

# --- Input form ---
st.subheader("Log a new workout")
with st.form("log_form"):
    exercise = st.text_input("Exercise name")
    sets = st.number_input("Sets", min_value=1, step=1)
    reps = st.number_input("Reps per set", min_value=1, step=1)
    weight = st.number_input("Weight (kg)", min_value=0.0, step=1.0)
    submitted = st.form_submit_button("Add Log")
    if submitted:
        if exercise:
            new_entry = {
                "Date": datetime.now().date(),
                "Exercise": exercise.strip().title(),
                "Sets": int(sets),
                "Reps": int(reps),
                "Weight": float(weight),
            }
            data = pd.concat([data, pd.DataFrame([new_entry])], ignore_index=True)
            save_data(data)
            st.success("Workout logged!")
        else:
            st.warning("Please enter an exercise name.")

# --- Show history ---
st.subheader("Workout History")
if data.empty:
    st.info("No workouts logged yet.")
else:
    data["Date"] = pd.to_datetime(data["Date"], format="mixed", errors="coerce").dt.date
    st.dataframe(data.sort_values("Date", ascending=False))

# --- Weekly progress (stacked bar) ---
st.subheader("📊 Weekly Progress")

if not data.empty:
    # Convert Date to datetime for week calculation
    data["Date"] = pd.to_datetime(data["Date"], format="mixed", errors="coerce")
    data["Week"] = data["Date"].apply(lambda d: d - timedelta(days=d.weekday()))

    exercise_options = ["All"] + sorted(data["Exercise"].dropna().unique())
    selected_ex = st.selectbox("Choose exercise for progress", exercise_options)

    df_plot = data.copy()
    if selected_ex != "All":
        df_plot = df_plot[df_plot["Exercise"] == selected_ex]

    # Volume per week & exercise
    df_plot["Volume"] = df_plot["Reps"] * df_plot["Sets"] * df_plot["Weight"]
    weekly = df_plot.groupby(["Week", "Exercise"])["Volume"].sum().reset_index()

    if not weekly.empty:
        fig, ax = plt.subplots()

        if selected_ex == "All":
            pivoted = weekly.pivot(index="Week", columns="Exercise", values="Volume").fillna(0)
            pivoted.plot(kind="bar", stacked=True, ax=ax)
            ax.set_title("Weekly Volume by Exercise")
            ax.set_ylabel("Total Volume (reps × sets × weight)")
            ax.set_xlabel("Week Starting")
        else:
            weekly = weekly.sort_values("Week")
            ax.bar(weekly["Week"], weekly["Volume"], color="skyblue")
            ax.set_title(f"Weekly Volume ({selected_ex})")
            ax.set_ylabel("Total Volume (reps × sets × weight)")
            ax.set_xlabel("Week Starting")

        ax.grid(True, axis="y", linestyle="--", alpha=0.6)
        st.pyplot(fig)
    else:
        st.info("No data for selected exercise.")

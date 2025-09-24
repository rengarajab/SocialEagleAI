import streamlit as st

# ---------------------------------------------------------
# Role: A friendly wellness assistant to track water intake
# ---------------------------------------------------------

st.set_page_config(page_title="💧 Water Intake Tracker", page_icon="💧", layout="centered")

st.title("💧 Water Intake Tracker")
st.caption("Stay hydrated with a friendly wellness assistant!")

# ---- Context / State ----
if "daily_goal" not in st.session_state:
    st.session_state.daily_goal = 3000  # ml
if "total_ml" not in st.session_state:
    st.session_state.total_ml = 0

# ---- Functions ----
def show_progress():
    goal = st.session_state.daily_goal
    total = st.session_state.total_ml
    pct = min(100, (total / goal) * 100)
    remaining = max(0, goal - total)

    st.metric("Total Intake", f"{total/1000:.1f} L / {goal/1000:.1f} L")
    st.progress(pct / 100)

    if total >= goal:
        st.success("🎉 Fantastic! You’ve met your goal — stay refreshed!")
    else:
        st.info(f"👉 You still need {remaining/1000:.1f} L. Keep sipping!")

def log_water(amount):
    st.session_state.total_ml += amount
    st.success(f"✅ Added {amount} ml.")
    show_progress()

# ---- UI ----
st.sidebar.header("⚙️ Settings")
goal_input = st.sidebar.number_input(
    "Daily goal (ml):", min_value=500, max_value=10000,
    value=st.session_state.daily_goal, step=100
)
if goal_input != st.session_state.daily_goal:
    st.session_state.daily_goal = goal_input
    st.session_state.total_ml = 0
    st.sidebar.info("Daily goal updated. Progress reset.")

st.write("### Log your water intake")
amount = st.number_input("Enter amount (ml):", min_value=50, max_value=2000, step=50)

col1, col2 = st.columns(2)
with col1:
    if st.button("➕ Add"):
        log_water(amount)
with col2:
    if st.button("📊 Show Progress"):
        show_progress()

st.divider()
st.caption("Tip: Small, regular sips keep you hydrated more effectively! 🚰")

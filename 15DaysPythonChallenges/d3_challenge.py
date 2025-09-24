import streamlit as st

st.set_page_config(page_title="Calculator", page_icon="🧮", layout="centered")
st.title("🧮Calculator")

# Initialize state
if "expression" not in st.session_state:
    st.session_state.expression = ""
if "history" not in st.session_state:
    st.session_state.history = ""  # to store last full operation

# --- Functions ---
def press(symbol):
    st.session_state.expression += str(symbol)

def clear():
    st.session_state.expression = ""
    st.session_state.history = ""

def backspace():
    st.session_state.expression = st.session_state.expression[:-1]

def calculate():
    try:
        expr = st.session_state.expression
        result = str(eval(expr))
        st.session_state.history = f"{expr} = {result}"  # store full operation
        st.session_state.expression = result
    except Exception:
        st.session_state.expression = "Error"
        st.session_state.history = ""

def toggle_sign():
    try:
        if st.session_state.expression.startswith("-"):
            st.session_state.expression = st.session_state.expression[1:]
        else:
            st.session_state.expression = "-" + st.session_state.expression
    except:
        st.session_state.expression = "Error"

# --- Display Bars ---

# Expression bar (current input)
st.markdown(
    f"""
    <div style="background-color:#222; color:#0f0; padding:15px; 
                font-size:28px; border-radius:8px; text-align:right;">
        {st.session_state.expression}
    </div>
    """,
    unsafe_allow_html=True,
)

# Layout (with Unicode ＋ symbol)
rows = [
    ["AC", "⌫", "+/-", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "＋"],  # use fullwidth plus
    ["%", "0", ".", "="],
]

# Operator mapping
ops_map = {"÷": "/", "×": "*", "−": "-", "＋": "+"}

# Buttons
for row in rows:
    cols = st.columns(len(row))
    for i, symbol in enumerate(row):
        if cols[i].button(symbol, use_container_width=True):
            if symbol == "AC":
                clear()
            elif symbol == "⌫":
                backspace()
            elif symbol == "=":
                calculate()
            elif symbol == "+/-":
                toggle_sign()
            elif symbol in ops_map:
                press(ops_map[symbol])
            else:
                press(symbol)
            st.rerun()

# History bar (readonly)
st.markdown(
    f"""
    <div style="background-color:#eee; color:#000; padding:8px; 
                font-size:18px; border-radius:6px; text-align:right; margin-bottom:4px;">
        {st.session_state.history}
    </div>
    """,
    unsafe_allow_html=True,
)

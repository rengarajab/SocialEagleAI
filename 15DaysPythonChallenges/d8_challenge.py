import streamlit as st

# ---------------------------
# Static exchange rates (1 FROM = rate TO)
# ---------------------------
RATES = {
    "USD_INR": 84,
    "INR_USD": 1 / 84,
    "USD_EUR": 0.92,
    "EUR_USD": 1 / 0.92,
    "USD_GBP": 0.78,
    "GBP_USD": 1 / 0.78,
    "EUR_INR": 91,
    "INR_EUR": 1 / 91,
    "GBP_INR": 105,
    "INR_GBP": 1 / 105,
}

CURRENCIES = ["USD", "INR", "EUR", "GBP"]

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="SBI Currency Converter Demo", page_icon="💱", layout="centered")

st.title("💱 SBI Currency Converter (Demo)")

col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox("From Currency", CURRENCIES, key="from", help="Currency you have",
                                 label_visibility="visible")
    st.markdown(
        """
        <style>
        div[data-baseweb="select"]:first-child {background-color: #c8f7c5 !important;}
        </style>
        """, unsafe_allow_html=True
    )

with col2:
    to_currency = st.selectbox("To Currency", CURRENCIES, key="to", help="Currency you want",
                               label_visibility="visible")
    st.markdown(
        """
        <style>
        div[data-baseweb="select"]:nth-child(2) {background-color: #fff8b0 !important;}
        </style>
        """, unsafe_allow_html=True
    )

amount = st.number_input("Enter Amount", min_value=0.0, format="%.2f", step=0.5, key="amount")

# ---------------------------
# Conversion logic
# ---------------------------
def convert_currency(from_cur: str, to_cur: str, amt: float):
    """Convert amt from one currency to another using static rates."""
    if from_cur == to_cur:
        return amt, 1.0
    rate_key = f"{from_cur}_{to_cur}"
    rate = RATES.get(rate_key)
    return (amt * rate, rate) if rate else (None, None)

if amount:
    converted, rate = convert_currency(from_currency, to_currency, amount)
    if converted is not None:
        st.success(f"Converted Amount: **{converted:.2f} {to_currency}**")
        st.caption(f"1 {from_currency} = {rate:.4f} {to_currency}")
    else:
        st.error("Rate not available for this currency pair.")

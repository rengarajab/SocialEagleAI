import re
import csv
import streamlit as st
import pandas as pd
from io import StringIO

# ---------------------------
# Helper Functions
# ---------------------------

def is_valid_email(email: str) -> bool:
    """Validate email using regex."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


def init_session_state():
    """Initialize session state for registrations."""
    if "registrations" not in st.session_state:
        st.session_state.registrations = []


def add_registration(name: str, email: str, event: str):
    """Add a new registration to session state."""
    st.session_state.registrations.append(
        {"Name": name.strip(), "Email": email.strip(), "Event": event}
    )


def get_registrations_df() -> pd.DataFrame:
    """Convert registrations list to a pandas DataFrame."""
    df = pd.DataFrame(st.session_state.registrations)
    if not df.empty:
        df.index = range(1, len(df) + 1)  # Start index from 1
    return df


def get_csv_download(df: pd.DataFrame) -> bytes:
    """Return CSV data as bytes for download."""
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    return csv_buffer.getvalue().encode("utf-8")


# ---------------------------
# Streamlit App Layout
# ---------------------------

st.set_page_config(page_title="Event Registration System", layout="centered")

# ---------------------------
# Custom Styles
# ---------------------------
st.markdown(
    """
    <style>
        /* === Form border === */
        div[data-testid="stForm"] {
            border: 4px solid #006400;
            border-radius: 10px;
            padding: 1.5rem;
            background-color: rgba(255,255,255,0.05);
        }

        /* === Sidebar styles === */
        section[data-testid="stSidebar"] h2 {
            color: green;
        }
        section[data-testid="stSidebar"] * {
            color: white;
        }
        section[data-testid="stSidebar"] {
            background-color: #2b2b2b;
        }

        /* === Download button === */
        section[data-testid="stSidebar"] div[data-testid="stDownloadButton"] button {
            background-color: #28a745;
            color: white;
            border: none;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            font-weight: 600;
        }
        section[data-testid="stSidebar"] div[data-testid="stDownloadButton"] button:hover {
            background-color: #218838;
        }

        /* === Whole page background === */
        [data-testid="stAppViewContainer"] {
            background-color: #228B22;
            color: white;
        }
        [data-testid="stHeader"] {
            background: transparent;
        }

        /* === Register button (RED COLOR) === */
        .stForm button,
        div[data-testid="stForm"] button,
        button[data-testid="baseButton-primary"],
        .stButton button,
        button[kind="primary"],
        .element-container button[type="submit"] {
            background-color: #dc3545 !important;
            color: white !important;
            font-weight: 600 !important;
            border: none !important;
            padding: 0.5rem 1rem !important;
            border-radius: 6px !important;
        }
        .stForm button:hover,
        div[data-testid="stForm"] button:hover,
        button[data-testid="baseButton-primary"]:hover,
        .stButton button:hover,
        button[kind="primary"]:hover,
        .element-container button[type="submit"]:hover {
            background-color: #b52a37 !important;
            color: white !important;
        }

        /* === st.success (WHITE NOTIFICATION) === */
        div[data-testid="stNotification"],
        div[data-testid="stAlert"],
        .stAlert,
        div[kind="success"],
        .element-container div[data-testid="stNotification"] {
            background-color: white !important;
            color: #28a745 !important;
            border: 2px solid #28a745 !important;
            border-radius: 8px !important;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3) !important;
            font-weight: bold !important;
            padding: 12px 16px !important;
            opacity: 1 !important;
        }
        
        /* Target the success message text specifically */
        div[data-testid="stNotification"] p,
        div[data-testid="stAlert"] p,
        .stAlert p {
            color: #28a745 !important;
            font-weight: bold !important;
            margin: 0 !important;
        }

        /* === BOLD dataframe header === */
        thead tr th {
            font-weight: bold !important;
            font-size: 16px !important;
        }
        
        /* Additional dataframe styling for better visibility */
        .stDataFrame table {
            border-collapse: collapse;
        }
        .stDataFrame th {
            background-color: rgba(0, 0, 0, 0.1) !important;
            font-weight: bold !important;
        }
        
        /* === Form field labels (WHITE AND BOLD) === */
        .stTextInput label,
        .stSelectbox label,
        div[data-testid="stForm"] label,
        .stForm label {
            color: white !important;
            font-weight: bold !important;
            font-size: 16px !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------
# Title
# ---------------------------
st.title("🎉 Event Registration System")

init_session_state()

st.markdown("---")

# ---------------------------
# Registration Form
# ---------------------------

st.subheader("Register for an Event")

with st.form("registration_form", clear_on_submit=True):
    name = st.text_input("Name")
    email = st.text_input("Email")
    event_choice = st.selectbox(
        "Select Event",
        ["Choose an event", "Tech Conference", "Workshop", "Webinar"],
    )

    submitted = st.form_submit_button("Register")

    if submitted:
        errors = []
        if not name.strip():
            errors.append("Name is required.")
        if not email.strip():
            errors.append("Email is required.")
        elif not is_valid_email(email):
            errors.append("Invalid email format.")
        if event_choice == "Choose an event":
            errors.append("Please select an event.")

        if errors:
            for err in errors:
                st.error(err)
        else:
            add_registration(name, email, event_choice)
            st.success(f"✅ Thank you {name}! You have registered for **{event_choice}**.")

# ---------------------------
# Sidebar (After form processing)
# ---------------------------
st.sidebar.header("Organizer Panel")

# Get current registrations for sidebar
current_registrations = st.session_state.registrations

if current_registrations:
    df_reg = get_registrations_df()
    st.sidebar.metric("Total Registrations", len(current_registrations))

    csv_bytes = get_csv_download(df_reg)
    st.sidebar.download_button(
        label="⬇️ Download CSV",
        data=csv_bytes,
        file_name="registrations.csv",
        mime="text/csv",
    )
else:
    st.sidebar.write("No registrations yet.")

# ---------------------------
# Display Registrations
# ---------------------------

if st.session_state.registrations:
    st.markdown("### 📋 Current Registrations")
    st.dataframe(get_registrations_df(), use_container_width=True)
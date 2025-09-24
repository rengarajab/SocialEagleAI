import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO
import base64

# ---------------------------
# Helper Functions
# ---------------------------

def init_session_state():
    """Initialize session state for order management."""
    if "order_items" not in st.session_state:
        st.session_state.order_items = []
    if "order_number" not in st.session_state:
        st.session_state.order_number = 1001
    if "final_bill" not in st.session_state:
        st.session_state.final_bill = None
    # Add session state for form reset
    if "reset_form" not in st.session_state:
        st.session_state.reset_form = False

def get_menu_items():
    """Return menu items with prices."""
    return {
        "Select an item": 0,
        "Idly": 20,
        "Vada": 10,
        "Bajji": 20,
        "Bonda": 20,
        "Dosa": 40
    }

def add_to_order(item_name, quantity, unit_price):
    """Add item to order list."""
    total_price = quantity * unit_price
    order_item = {
        "item": item_name,
        "quantity": quantity,
        "unit_price": unit_price,
        "total_price": total_price
    }
    st.session_state.order_items.append(order_item)
    # Clear the widget states after adding
    if "menu_select" in st.session_state:
        del st.session_state["menu_select"]
    if "quantity_input" in st.session_state:
        del st.session_state["quantity_input"]

def remove_from_order(index):
    """Remove item from order list."""
    if 0 <= index < len(st.session_state.order_items):
        st.session_state.order_items.pop(index)

def calculate_bill():
    """Calculate total bill with GST."""
    if not st.session_state.order_items:
        return None
    
    subtotal = sum(item["total_price"] for item in st.session_state.order_items)
    gst_amount = subtotal * 0.08
    total_amount = subtotal + gst_amount
    
    return {
        "order_number": st.session_state.order_number,
        "items": st.session_state.order_items.copy(),
        "subtotal": subtotal,
        "gst_amount": gst_amount,
        "total_amount": total_amount,
        "order_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def generate_pdf_content(bill_data):
    """Generate PDF content as HTML for download."""
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Restaurant Bill</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; }}
            .header {{ text-align: center; margin-bottom: 30px; }}
            .bill-details {{ margin-bottom: 20px; }}
            table {{ width: 100%; border-collapse: collapse; margin-bottom: 20px; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
            th {{ background-color: #f2f2f2; }}
            .total-section {{ margin-top: 20px; text-align: right; }}
            .total-row {{ font-weight: bold; font-size: 1.1em; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Renga Restaurant</h1>
            <h2>Order Bill</h2>
        </div>
        
        <div class="bill-details">
            <p><strong>Order Number:</strong> {bill_data['order_number']}</p>
            <p><strong>Date & Time:</strong> {bill_data['order_time']}</p>
        </div>
        
        <table>
            <thead>
                <tr>
                    <th>Item</th>
                    <th>Quantity</th>
                    <th>Unit Price (Rs.)</th>
                    <th>Total (Rs.)</th>
                </tr>
            </thead>
            <tbody>
    """
    
    for item in bill_data['items']:
        html_content += f"""
                <tr>
                    <td>{item['item']}</td>
                    <td>{item['quantity']}</td>
                    <td>{item['unit_price']:.2f}</td>
                    <td>{item['total_price']:.2f}</td>
                </tr>
        """
    
    html_content += f"""
            </tbody>
        </table>
        
        <div class="total-section">
            <p>Subtotal: Rs. {bill_data['subtotal']:.2f}</p>
            <p>GST (8%): Rs. {bill_data['gst_amount']:.2f}</p>
            <p class="total-row">Total Amount: Rs. {bill_data['total_amount']:.2f}</p>
        </div>
        
        <div style="text-align: center; margin-top: 30px;">
            <p>Thank you for dining with us!</p>
        </div>
    </body>
    </html>
    """
    
    return html_content

def clear_order():
    """Clear current order and prepare for new order."""
    st.session_state.order_items = []
    st.session_state.final_bill = None
    st.session_state.order_number += 1
    st.session_state.reset_form = True
    
    # Clear widget session state explicitly
    if "menu_select" in st.session_state:
        del st.session_state["menu_select"]
    if "quantity_input" in st.session_state:
        del st.session_state["quantity_input"]

# ---------------------------
# Streamlit App Configuration
# ---------------------------

st.set_page_config(
    page_title="Restaurant Order & Billing",
    page_icon="🍽️",
    layout="wide"
)

# ---------------------------
# Custom Styles - Enhanced with Spacing Control
# ---------------------------

st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #ff9a56 0%, #ffad56 100%);
            color: #2c3e50;
        }
        
        /* Remove default Streamlit spacing and white bars */
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 0rem !important;
            max-width: 100% !important;
        }
        
        /* Remove extra spacing between sections */
        .element-container {
            margin-bottom: 0rem !important;
        }
        
        /* Reduce spacing in main content area */
        .main .block-container {
            padding-top: 1rem !important;
            padding-bottom: 0rem !important;
        }
        
        /* Hide Streamlit default elements that create white spacing */
        .css-1d391kg, .css-18e3th9, .css-1y4p8pa {
            padding: 0 !important;
            margin: 0 !important;
        }
        
        /* Remove gaps between containers */
        div[data-testid="stVerticalBlock"] > div {
            gap: 0rem !important;
        }
        
        /* Enhanced Sidebar Styling */
        .css-1d391kg, .css-1544g2n, .css-1n76uvr, .stSidebar {
            background: linear-gradient(180deg, #2c3e50 0%, #34495e 50%, #4a6741 100%) !important;
        }
        
        .stSidebar .stMarkdown {
            color: #ecf0f1 !important;
        }
        
        .stSidebar h1, .stSidebar h2, .stSidebar h3 {
            color: #f39c12 !important;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
            font-weight: bold;
        }
        
        .stSidebar .stMarkdown p {
            color: #bdc3c7 !important;
            font-size: 14px;
        }
        
        .stSidebar .stMarkdown strong {
            color: #e74c3c !important;
        }
        
        .stSidebar .stMetric {
            background: rgba(255, 255, 255, 0.1);
            padding: 10px;
            border-radius: 10px;
            margin: 5px 0;
            border-left: 4px solid #f39c12;
        }
        
        .stSidebar .stMetric .metric-container {
            background: transparent !important;
        }
        
        .stSidebar .stMetric label {
            color: #ecf0f1 !important;
            font-weight: bold;
        }
        
        .stSidebar .stMetric [data-testid="metric-value"] {
            color: #27ae60 !important;
            font-size: 1.2em;
            font-weight: bold;
        }
        
        /* Sidebar menu items styling */
        .sidebar-menu-item {
            background: rgba(52, 73, 94, 0.7);
            padding: 8px 12px;
            margin: 3px 0;
            border-radius: 8px;
            border-left: 4px solid #e67e22;
            transition: all 0.3s ease;
        }
        
        .sidebar-menu-item:hover {
            background: rgba(231, 76, 60, 0.2);
            transform: translateX(5px);
        }
        
        /* Sidebar header enhancement */
        .sidebar-header {
            background: linear-gradient(45deg, #e74c3c, #f39c12);
            padding: 15px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        }
        
        .sidebar-section {
            background: rgba(255, 255, 255, 0.05);
            padding: 15px;
            border-radius: 12px;
            margin: 15px 0;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        }
        
        .main-header {
            text-align: center;
            color: #fff;
            font-size: 3rem;
            font-weight: bold;
            margin-bottom: 1rem !important;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            background: rgba(0,0,0,0.1);
            padding: 1rem;
            border-radius: 15px;
        }
        
        .order-section {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 2rem;
            margin-bottom: 1rem !important;
            margin-top: 0.5rem !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        
        .current-order {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 2rem;
            margin-bottom: 1rem !important;
            margin-top: 0.5rem !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        }
        
        .bill-section {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 2rem;
            margin-top: 0.5rem !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.1);
            border-left: 5px solid #27ae60;
        }
        
        .order-item {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 1rem;
            margin-bottom: 1rem;
            border-left: 4px solid #3498db;
        }
        
        .remove-btn {
            background-color: #e74c3c !important;
            color: white !important;
        }
        
        .confirm-btn {
            background-color: #27ae60 !important;
            color: white !important;
        }
        
        .final-confirm-btn {
            background-color: #2980b9 !important;
            color: white !important;
        }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Main App
# ---------------------------

init_session_state()

# Header
st.markdown('<div class="main-header">🍽️ Renga Restaurant<br>Order & Billing System</div>', unsafe_allow_html=True)

# Order Section (removed container wrapper to eliminate white space)
st.markdown('<div class="order-section">', unsafe_allow_html=True)
st.subheader("📋 Place Your Order")

# Menu selection row
col1, col2, col3, col4 = st.columns([3, 1, 2, 2])

menu_items = get_menu_items()

with col1:
    selected_item = st.selectbox(
        "Select Menu Item:",
        list(menu_items.keys()),
        index=0,  # Always start with first item (Select an item)
        key="menu_select"
    )

with col2:
    if selected_item != "Select an item":
        quantity = st.number_input(
            "Quantity:",
            min_value=1,
            max_value=10,
            value=1,
            key="quantity_input"
        )
    else:
        quantity = 0
        st.text_input("Quantity:", value="", disabled=True)

with col3:
    if selected_item != "Select an item":
        unit_price = menu_items[selected_item]
        total_price = quantity * unit_price
        st.text_input(
            "Total Price:",
            value=f"Rs. {total_price}",
            disabled=True
        )
    else:
        st.text_input("Total Price:", value="Rs. 0", disabled=True)

with col4:
    if selected_item != "Select an item":
        if st.button("✅ Add to Order", key="add_item"):
            add_to_order(selected_item, quantity, menu_items[selected_item])
            st.success(f"Added {quantity} x {selected_item} to your order!")
            st.rerun()
    else:
        st.button("✅ Add to Order", disabled=True)

st.markdown('</div>', unsafe_allow_html=True)

# Current Order Display (removed container wrapper to eliminate white space)
if st.session_state.order_items:
    st.markdown('<div class="current-order">', unsafe_allow_html=True)
    st.subheader("🛒 Current Order")
    
    for i, item in enumerate(st.session_state.order_items):
        col1, col2 = st.columns([4, 1])
        
        with col1:
            st.markdown(f'''
                <div class="order-item">
                    <strong>{item["item"]}</strong><br>
                    Quantity: {item["quantity"]} | Unit Price: Rs. {item["unit_price"]} | 
                    Total: <strong>Rs. {item["total_price"]}</strong>
                </div>
            ''', unsafe_allow_html=True)
        
        with col2:
            if st.button("🗑️ Remove", key=f"remove_{i}"):
                remove_from_order(i)
                st.rerun()
    
    # Final Confirmation Button
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎯 Final Confirmation & Generate Bill", key="final_confirm", use_container_width=True):
            st.session_state.final_bill = calculate_bill()
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)

# Bill Display (removed container wrapper to eliminate white space)
if st.session_state.final_bill:
    st.markdown('<div class="bill-section">', unsafe_allow_html=True)
    st.subheader("🧾 Final Bill")
    
    bill = st.session_state.final_bill
    
    # Restaurant and Order Details
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**🏪 South Indian Restaurant**")
        st.markdown("**📞 Contact:** +91 9876543210")
    with col2:
        st.markdown(f"**📋 Order Number:** {bill['order_number']}")
        st.markdown(f"**📅 Date & Time:** {bill['order_time']}")
    
    st.markdown("---")
    
    # Bill Items Table
    bill_df = pd.DataFrame([
        {
            "Item": item["item"],
            "Qty": item["quantity"],
            "Unit Price (Rs.)": f"{item['unit_price']:.2f}",
            "Total (Rs.)": f"{item['total_price']:.2f}"
        }
        for item in bill["items"]
    ])
    
    st.dataframe(bill_df, use_container_width=True, hide_index=True)
    
    # Bill Summary
    col1, col2 = st.columns([2, 1])
    with col2:
        st.markdown("---")
        st.markdown(f"**Subtotal:** Rs. {bill['subtotal']:.2f}")
        st.markdown(f"**GST (8%):** Rs. {bill['gst_amount']:.2f}")
        st.markdown("---")
        st.markdown(f"**🎯 Total Amount:** Rs. {bill['total_amount']:.2f}", unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Action Buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Generate PDF content
        pdf_content = generate_pdf_content(bill)
        pdf_bytes = pdf_content.encode('utf-8')
        
        st.download_button(
            label="📄 Download Bill as PDF",
            data=pdf_bytes,
            file_name=f"bill_{bill['order_number']}.html",
            mime="text/html"
        )
    
    with col2:
        if st.button("🆕 New Order"):
            clear_order()
            st.success("Ready for new order!")
            st.rerun()
    
    with col3:
        if st.button("📱 Share Bill"):
            st.info("Bill details copied to share!")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Enhanced Sidebar with improved styling
st.sidebar.markdown('<div class="sidebar-header"><h2>🎯 Order Dashboard</h2></div>', unsafe_allow_html=True)

# Summary Statistics with enhanced styling
if st.session_state.order_items or st.session_state.final_bill:
    st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.sidebar.markdown("### 📊 Order Summary")
    
    if st.session_state.final_bill:
        st.sidebar.metric("🔢 Order Number", st.session_state.final_bill['order_number'])
        st.sidebar.metric("🛍️ Total Items", len(st.session_state.final_bill['items']))
        st.sidebar.metric("💰 Final Amount", f"Rs. {st.session_state.final_bill['total_amount']:.2f}")
    else:
        current_total = sum(item["total_price"] for item in st.session_state.order_items)
        st.sidebar.metric("🛒 Items in Cart", len(st.session_state.order_items))
        st.sidebar.metric("💸 Current Total", f"Rs. {current_total:.2f}")
    
    st.sidebar.markdown('</div>', unsafe_allow_html=True)

# Enhanced Menu Display in Sidebar
st.sidebar.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
st.sidebar.markdown("### 📋 Menu")
st.sidebar.markdown("**Available Items:**")
menu_items = get_menu_items()
for item, price in menu_items.items():
    if item != "Select an item":
        st.sidebar.markdown(f'''
            <div class="sidebar-menu-item">
                🍴 <strong>{item}</strong> - Rs. {price}
            </div>
        ''', unsafe_allow_html=True)
st.sidebar.markdown('</div>', unsafe_allow_html=True)

# Enhanced Instructions section
with st.expander("📖 How to Use"):
    st.markdown("""
    **Step-by-step guide:**
    
    1. **Select Item:** Choose from the dropdown menu
    2. **Set Quantity:** Enter the number of items you want
    3. **Check Price:** View the calculated total price
    4. **Add to Order:** Click 'Add to Order' to add the item
    5. **Review Order:** Check your current order below
    6. **Remove Items:** Use the remove button if needed
    7. **Final Confirmation:** Click to generate the bill
    8. **Download Bill:** Save your bill as HTML file
    9. **New Order:** Start a fresh order when ready
    
    **Features:**
    - GST automatically calculated at 8%
    - Order numbering system
    - Downloadable bill
    - Interactive order management
    - Auto-reset form fields after adding items
    - Optimized spacing to remove white bars
    """)
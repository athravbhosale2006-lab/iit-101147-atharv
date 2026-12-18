import streamlit as st
import pandas as pd

# Page setup
st.set_page_config(page_title="Vaibhav Agro", page_icon="🌱", layout="wide")

# Custom green agricultural theme
st.markdown("""
    <style>
    .main-header {
        font-size: 42px;
        font-weight: bold;
        color: #1B5E20;
        text-align: center;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 18px;
        color: #4E342E;
        text-align: center;
        margin-bottom: 30px;
    }
    .product-card {
        background-color: #F1F8E9;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #C5E1A5;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🌱 Vaibhav Agro</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Quality Seeds, Fertilizers & Modern Farming Solutions</p>', unsafe_allow_html=True)

# Sidebar Navigation
menu = st.sidebar.radio("Navigate", ["Home", "Products", "Weather Check", "Order Inquiry"])

if menu == "Home":
    st.image("https://images.unsplash.com/photo-1500937386664-56d1dfef3854?w=1200", use_container_width=True)
    
    st.write("### Why Choose Vaibhav Agro?")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**🌾 High-Yield Seeds**\n\nCertified seeds tested for maximum germination and crop health.")
    with col2:
        st.success("**🧪 Organic Fertilizers**\n\nEco-friendly nutrients that enrich soil fertility long-term.")
    with col3:
        st.warning("**🚜 Farm Support**\n\nTrusted by local farmers across Maharashtra for reliable advice.")

elif menu == "Products":
    st.subheader("Our Agro Products")
    
    products = [
        {"name": "Hybrid Soybean Seeds", "category": "Seeds", "price": "₹450 / kg", "stock": "In Stock"},
        {"name": "Organic Vermicompost", "category": "Fertilizer", "price": "₹300 / bag", "stock": "In Stock"},
        {"name": "NPK 19-19-19 Booster", "category": "Fertilizer", "price": "₹850 / 5kg", "stock": "In Stock"},
        {"name": "Drip Irrigation Kit", "category": "Equipment", "price": "₹4,500 / set", "stock": "Limited"},
        {"name": "Neem Oil Bio-Pesticide", "category": "Protection", "price": "₹380 / liter", "stock": "In Stock"},
    ]
    
    df = pd.DataFrame(products)
    
    category_filter = st.selectbox("Filter by Category", ["All"] + list(df["category"].unique()))
    if category_filter != "All":
        df = df[df["category"] == category_filter]
        
    st.dataframe(df, use_container_width=True, hide_index=True)

elif menu == "Weather Check":
    st.subheader("Quick Crop Weather Tip")
    city = st.text_input("Enter your city / village name", "Pune")
    if st.button("Check Advisory"):
        st.success(f"Advisory for **{city}**: Suitable for standard irrigation and soil preparation. Avoid spraying pesticides during peak afternoon heat.")

elif menu == "Order Inquiry":
    st.subheader("Place an Order / Request a Callback")
    with st.form("order_form"):
        name = st.text_input("Farmer Name")
        phone = st.text_input("Mobile Number")
        product = st.selectbox("Select Product", [
            "Hybrid Soybean Seeds",
            "Organic Vermicompost",
            "NPK 19-19-19 Booster",
            "Drip Irrigation Kit",
            "Neem Oil Bio-Pesticide"
        ])
        qty = st.number_input("Quantity", min_value=1, value=1)
        submit = st.form_submit_button("Submit Inquiry")
        
        if submit:
            if name and phone:
                st.success(f"Thank you, {name}! Your inquiry for {qty}x {product} has been received. We will call you at {phone}.")
            else:
                st.error("Please enter both your name and mobile number.")
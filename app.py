import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Credit Card Fraud Detection", layout="wide")

# Custom CSS to style primary buttons and accents in warm Orange
st.markdown(
    """
    <style>
    div.stButton > button[kind="primary"] {
        background-color: #f97316 !important;
        border-color: #f97316 !important;
        color: white !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #ea580c !important;
        border-color: #ea580c !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Load trained model
model = joblib.load("fraud_model.pkl")

category_map = {
    0: "Clothing",
    1: "Electronics",
    2: "Food",
    3: "Grocery",
    4: "Travel",
}

# Navigation Tabs
tab1, tab2 = st.tabs(["🏠 Home Page", "🔍 Prediction Page"])

# --- PAGE 1: ORANGE HOME PAGE ---
with tab1:
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #ea580c 0%, #f97316 60%, #fb923c 100%); 
                    padding: 28px; border-radius: 14px; color: white; margin-bottom: 20px;
                    box-shadow: 0 8px 20px rgba(234, 88, 12, 0.25);">
            <h1 style="margin:0; color:white;">💳 Credit Card Fraud Detection System</h1>
            <p style="margin-top:8px; font-size:16px; opacity:0.95;">
                Powered by a <strong>Random Forest Classifier</strong> to detect suspicious card transactions and outliers in real time.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Total Test Records", "2,000")
    k2.metric("Genuine Swipes (0)", "1,969", "98.45%")
    k3.metric("Actual Fraud Cases (1)", "31", "1.55%")
    k4.metric("Model Accuracy", "98.6%")

    st.warning("👉 Click the **🔍 Prediction Page** tab above to test a transaction live!")

# --- PAGE 2: PREDICTION PAGE WITH SIDEBAR ---
with tab2:
    st.subheader("Live Transaction Fraud Checker")

    left_col, right_col = st.columns([2, 1])

    with left_col:
        c1, c2 = st.columns(2)
        with c1:
            amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=150.0)
            hour = st.slider("Transaction Hour (0–23)", 0, 23, 14)
            cat_name = st.selectbox("Merchant Category", list(category_map.values()))
            cat = [k for k, v in category_map.items() if v == cat_name][0]
            foreign = st.selectbox("Foreign Transaction", ["No (0)", "Yes (1)"])
            foreign_val = 1 if "1" in foreign else 0

        with c2:
            loc = st.selectbox("Location Mismatch", ["No (0)", "Yes (1)"])
            loc_val = 1 if "1" in loc else 0
            trust = st.slider("Device Trust Score", 0, 100, 75)
            velocity = st.number_input("Transactions in Last 24h", min_value=0, value=2)
            age = st.number_input("Cardholder Age", min_value=18, max_value=100, value=35)

        b1, b2 = st.columns(2)
        predict_clicked = b1.button("Predict Transaction", type="primary", use_container_width=True)
        clear_clicked = b2.button("Clear", use_container_width=True)

    with right_col:
        st.markdown("### 📋 Prediction Result")
        if clear_clicked:
            st.info("Cleared! Enter values and click Predict.")
        elif predict_clicked:
            input_df = pd.DataFrame(
                [[amount, hour, cat, foreign_val, loc_val, trust, velocity, age]],
                columns=[
                    "amount",
                    "transaction_hour",
                    "merchant_category",
                    "foreign_transaction",
                    "location_mismatch",
                    "device_trust_score",
                    "velocity_last_24h",
                    "cardholder_age",
                ],
            )
            pred = model.predict(input_df)[0]
            if pred == 1:
                st.error("🚨 ALERT: Fraudulent Transaction Detected!")
            else:
                st.success("✅ SAFE: Genuine Transaction")

            st.write(f"**Amount:** ${amount:,.2f} | **Category:** {cat_name}")
            st.write(f"**Hour:** {hour}:00 | **Trust Score:** {trust}")
            st.write(f"**Foreign:** {foreign} | **Mismatch:** {loc}")
        else:
            st.write("Awaiting prediction...")

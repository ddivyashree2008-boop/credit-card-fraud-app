import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Credit Card Fraud Detection", layout="wide")

if "page" not in st.session_state:
    st.session_state.page = "Home"

st.markdown(
    """
    <style>
    div.stButton > button[kind="primary"] {
        background-color: #f97316 !important;
        border-color: #f97316 !important;
        color: white !important;
        font-weight: 700 !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #ea580c !important;
        border-color: #ea580c !important;
    }
    .kpi-box {
        background: #ffffff;
        border: 1px solid #fed7aa;
        border-radius: 12px;
        padding: 18px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04);
        margin-bottom: 12px;
    }
    .feat-box {
        background: #fff7ed;
        border: 1px solid #ffedd5;
        border-radius: 12px;
        padding: 18px;
        height: 100%;
        margin-bottom: 12px;
    }
    .stat-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 4px solid #f97316;
        border-radius: 10px;
        padding: 14px 16px;
        margin-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def load_model():
    return joblib.load("fraud_model.pkl")


model = load_model()

reverse_category_map = {
    "Clothing": 0,
    "Electronics": 1,
    "Food": 2,
    "Grocery": 3,
    "Travel": 4,
}

# Top Navigation Bar
nav1, nav2, _ = st.columns((1, 1, 4))
with nav1:
    if st.button(
        "🏠 Home Page",
        type="primary" if st.session_state.page == "Home" else "secondary",
        use_container_width=True,
    ):
        st.session_state.page = "Home"
        st.rerun()
with nav2:
    if st.button(
        "🔍 Prediction Page",
        type="primary" if st.session_state.page == "Prediction" else "secondary",
        use_container_width=True,
    ):
        st.session_state.page = "Prediction"
        st.rerun()

st.divider()

# --- PAGE 1: RICH ORANGE HOME PAGE ---
if st.session_state.page == "Home":
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #ea580c 0%, #f97316 60%, #fb923c 100%); 
                    padding: 32px; border-radius: 16px; color: white; margin-bottom: 24px;
                    box-shadow: 0 10px 25px rgba(234, 88, 12, 0.25);">
            <div style="font-size: 12px; text-transform: uppercase; letter-spacing: 1.5px; opacity: 0.9; font-weight: 700;">
                Real-Time Anomaly & Risk Intelligence
            </div>
            <h1 style="margin: 6px 0 10px 0; color:white; font-size: 32px;">💳 Credit Card Fraud Detection System</h1>
            <p style="margin: 0; font-size: 16px; opacity: 0.95; max-width: 780px; line-height: 1.5;">
                Powered by a pre-trained <strong>Random Forest Classifier</strong> (<code>fraud_model.pkl</code>) trained to detect high-risk spending spikes, 
                unusual transaction hours, device trust drops, and location mismatches before losses occur.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            """
            <div class="kpi-box" style="border-top: 4px solid #f97316;">
                <div style="font-size: 12px; color: #6b7280; font-weight: 700;">TOTAL TEST RECORDS</div>
                <div style="font-size: 28px; font-weight: 800; color: #111827; margin: 4px 0;">2,000</div>
                <div style="font-size: 12px; color: #ea580c; font-weight: 600;">Evaluated Transactions</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            """
            <div class="kpi-box" style="border-top: 4px solid #16a34a;">
                <div style="font-size: 12px; color: #6b7280; font-weight: 700;">GENUINE SWIPES (0)</div>
                <div style="font-size: 28px; font-weight: 800; color: #16a34a; margin: 4px 0;">1,969</div>
                <div style="font-size: 12px; color: #4b5563;">98.45% Normal Activity</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            """
            <div class="kpi-box" style="border-top: 4px solid #dc2626;">
                <div style="font-size: 12px; color: #6b7280; font-weight: 700;">ACTUAL FRAUD CASES (1)</div>
                <div style="font-size: 28px; font-weight: 800; color: #dc2626; margin: 4px 0;">31</div>
                <div style="font-size: 12px; color: #4b5563;">1.55% High-Risk Outliers</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            """
            <div class="kpi-box" style="border-top: 4px solid #f59e0b;">
                <div style="font-size: 12px; color: #6b7280; font-weight: 700;">MODEL ACCURACY</div>
                <div style="font-size: 28px; font-weight: 800; color: #d97706; margin: 4px 0;">98.6%</div>
                <div style="font-size: 12px; color: #4b5563;">Random Forest Engine</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown(
            """
            <div class="feat-box">
                <div style="font-size: 22px; margin-bottom: 6px;">🛡️</div>
                <div style="font-weight: 700; color: #9a3412; font-size: 16px; margin-bottom: 6px;">Multi-Feature Screening</div>
                <div style="font-size: 13px; color: #4b5563; line-height: 1.5;">
                    Analyzes 8 behavioral signals simultaneously—including transaction amount spikes, device trust scores, and 24-hour transaction velocity.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f2:
        st.markdown(
            """
            <div class="feat-box">
                <div style="font-size: 22px; margin-bottom: 6px;">🌍</div>
                <div style="font-weight: 700; color: #9a3412; font-size: 16px; margin-bottom: 6px;">Geo & Foreign Risk Flags</div>
                <div style="font-size: 13px; color: #4b5563; line-height: 1.5;">
                    Detects cross-border foreign transactions and billing-to-merchant location mismatches immediately to stop unauthorized card usage.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f3:
        st.markdown(
            """
            <div class="feat-box">
                <div style="font-size: 22px; margin-bottom: 6px;">⚡</div>
                <div style="font-weight: 700; color: #9a3412; font-size: 16px; margin-bottom: 6px;">Instant Live Verification</div>
                <div style="font-size: 13px; color: #4b5563; line-height: 1.5;">
                    Enter any new card swipe on the Prediction Page to classify it as Genuine or Fraudulent in milliseconds.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("### 📊 Extra Stats & Model Highlights")

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        st.markdown(
            """
            <div class="stat-box">
                <div style="font-size: 11px; color: #64748b; font-weight: 700;">DATASET SIZE</div>
                <div style="font-size: 18px; font-weight: 800; color: #1e293b;">10,000 Rows</div>
                <div style="font-size: 12px; color: #64748b;">8,000 Train / 2,000 Test</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with s2:
        st.markdown(
            """
            <div class="stat-box">
                <div style="font-size: 11px; color: #64748b; font-weight: 700;">MERCHANT CATEGORIES</div>
                <div style="font-size: 18px; font-weight: 800; color: #1e293b;">5 Sectors</div>
                <div style="font-size: 12px; color: #64748b;">Clothing, Electronics, Food, Grocery, Travel</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with s3:
        st.markdown(
            """
            <div class="stat-box">
                <div style="font-size: 11px; color: #64748b; font-weight: 700;">PRECISION (FRAUD)</div>
                <div style="font-size: 18px; font-weight: 800; color: #16a34a;">100%</div>
                <div style="font-size: 12px; color: #64748b;">Zero False Alarms on Test Set</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with s4:
        st.markdown(
            """
            <div class="stat-box">
                <div style="font-size: 11px; color: #64748b; font-weight: 700;">TOP OUTLIER TRIGGERS</div>
                <div style="font-size: 18px; font-weight: 800; color: #ea580c;">High Amt + Low Trust</div>
                <div style="font-size: 12px; color: #64748b;">+ Foreign / Location Mismatch</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    if st.button(
        "🚀 Go to Prediction Page →", type="primary", use_container_width=True
    ):
        st.session_state.page = "Prediction"
        st.rerun()

# --- PAGE 2: PREDICTION PAGE WITH SIDEBAR ---
elif st.session_state.page == "Prediction":
    st.subheader("🔍 Live Transaction Fraud Checker")
    left_col, right_col = st.columns((2, 1))

    with left_col:
        c1, c2 = st.columns(2)
        with c1:
            amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=150.0)
            hour = st.slider("Transaction Hour (0–23)", 0, 23, 14)
            cat_name = st.selectbox("Merchant Category", list(reverse_category_map.keys()))
            cat = reverse_category_map.get(cat_name, 0)
            foreign = st.selectbox("Foreign Transaction", ("No (0)", "Yes (1)"))
            foreign_val = 1 if "1" in foreign else 0

        with c2:
            loc = st.selectbox("Location Mismatch", ("No (0)", "Yes (1)"))
            loc_val = 1 if "1" in loc else 0
            trust = st.slider("Device Trust Score", 0, 100, 75)
            velocity = st.number_input("Transactions in Last 24h", min_value=0, value=2)
            age = st.number_input("Cardholder Age", min_value=18, max_value=100, value=35)

        b1, b2, b3 = st.columns(3)
        back_clicked = b1.button("← Back to Home", use_container_width=True)
        clear_clicked = b2.button("Clear", use_container_width=True)
        predict_clicked = b3.button(
            "Predict Transaction", type="primary", use_container_width=True
        )

        if back_clicked:
            st.session_state.page = "Home"
            st.rerun()

    with right_col:
        st.markdown("### 📋 Prediction Result")
        if clear_clicked:
            st.info("Cleared! Enter values and click Predict.")
        elif predict_clicked:
            row_dict = {
                "amount": amount,
                "transaction_hour": hour,
                "merchant_category": cat,
                "foreign_transaction": foreign_val,
                "location_mismatch": loc_val,
                "device_trust_score": trust,
                "velocity_last_24h": velocity,
                "cardholder_age": age,
            }
            input_df = pd.DataFrame.from_records((row_dict,))
            pred = int(model.predict(input_df).item())
            if pred == 1:
                st.error("🚨 ALERT: Fraudulent Transaction Detected!")
            else:
                st.success("✅ SAFE: Genuine Transaction")

            st.write(f"**Amount:** ${amount:,.2f} | **Category:** {cat_name}")
            st.write(f"**Hour:** {hour}:00 | **Trust Score:** {trust}")
            st.write(f"**Foreign:** {foreign} | **Mismatch:** {loc}")
        else:
            st.write("Awaiting prediction...")

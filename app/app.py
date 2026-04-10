import streamlit as st
import pickle
import pandas as pd
import time

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(page_title="Fraud Detection", page_icon="💳", layout="centered")

# ===============================
# PREMIUM CSS (GLASS + DARK + LABEL FIX)
# ===============================
st.markdown("""
<style>

/* BACKGROUND */
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

/* GLASS CONTAINER */
.block-container {
    background: rgba(255, 255, 255, 0.05);
    padding: 2rem;
    border-radius: 20px;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

/* LABEL FIX */
label {
    color: white !important;
    font-weight: 600 !important;
    font-size: 15px !important;
}

/* INPUT */
input, .stNumberInput input {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 8px;
}

/* SELECT */
div[data-baseweb="select"] {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 8px;
}

/* DROPDOWN TEXT */
div[data-baseweb="select"] span {
    color: white !important;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(90deg, #38bdf8, #0ea5e9);
    color: white;
    font-weight: bold;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    border: none;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.05);
    background: linear-gradient(90deg, #0ea5e9, #0284c7);
}

/* TITLE */
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
}

/* SUBTITLE */
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #cbd5f5;
    margin-bottom: 20px;
}

/* RESULT ANIMATION */
.result-box {
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    animation: fadeIn 1s ease-in-out;
}

.success {
    background-color: rgba(34,197,94,0.2);
    color: #22c55e;
}

.error {
    background-color: rgba(239,68,68,0.2);
    color: #ef4444;
}

@keyframes fadeIn {
    from {opacity: 0; transform: translateY(10px);}
    to {opacity: 1; transform: translateY(0);}
}

</style>
""", unsafe_allow_html=True)

# ===============================
# LOAD MODEL
# ===============================
model = pickle.load(open("models/model.pkl", "rb"))
feature_names = pickle.load(open("models/features.pkl", "rb"))

# ===============================
# PREDICTION FUNCTION
# ===============================
def predict(input_dict):
    df = pd.DataFrame([input_dict])
    df = pd.get_dummies(df)
    df = df.reindex(columns=feature_names, fill_value=0)
    return model.predict(df)

# ===============================
# HEADER
# ===============================
st.markdown('<div class="title">💳 Smart Fraud Detection System</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Secure your online transactions with AI</div>', unsafe_allow_html=True)

st.divider()

# ===============================
# INPUT UI
# ===============================
col1, col2 = st.columns(2)

with col1:
    amount = st.number_input("💰 Amount (₹)", min_value=0.0)
    transaction_time = st.selectbox("⏰ Time", ["Morning", "Afternoon", "Evening", "Night"])
    foreign = st.selectbox("🌍 Foreign Transaction?", ["No", "Yes"])
    trust_level = st.selectbox("🔐 Device Trust", ["High", "Medium", "Low"])

with col2:
    location = st.selectbox("📍 Location Mismatch?", ["No", "Yes"])
    activity = st.selectbox("📊 Activity (24 hrs)", ["Low (1-3)", "Medium (4-6)", "High (7-10)", "Very High (10+)"])
    age = st.number_input("👤 Age", min_value=18)
    merchant = st.selectbox("🛒 Category", ["Food", "Travel", "Shopping", "Bills", "Entertainment"])

# ===============================
# MAPPING
# ===============================
time_map = {"Morning": 9, "Afternoon": 14, "Evening": 19, "Night": 2}
foreign_transaction = 1 if foreign == "Yes" else 0
location_mismatch = 1 if location == "Yes" else 0

trust_map = {"High": 0.9, "Medium": 0.5, "Low": 0.1}
activity_map = {
    "Low (1-3)": 2,
    "Medium (4-6)": 5,
    "High (7-10)": 8,
    "Very High (10+)": 12
}

st.divider()

# ===============================
# BUTTON + LOADING + RESULT
# ===============================
if st.button("🔍 Check Transaction", use_container_width=True):

    with st.spinner("Analyzing transaction..."):
        time.sleep(1.5)

    sample = {
        "amount": amount,
        "transaction_hour": time_map[transaction_time],
        "foreign_transaction": foreign_transaction,
        "location_mismatch": location_mismatch,
        "device_trust_score": trust_map[trust_level],
        "velocity_last_24h": activity_map[activity],
        "cardholder_age": age,
        "merchant_category": merchant
    }

    prediction = predict(sample)

    if prediction[0] == 1:
        st.markdown('<div class="result-box error">🚨 Fraud Transaction Detected!</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="result-box success">✅ Safe Transaction</div>', unsafe_allow_html=True)
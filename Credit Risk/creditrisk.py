import streamlit as st
import pandas as pd
import joblib
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="SME Credit Risk App", layout="centered")

# ---------------- BACKGROUND FUNCTION ----------------
def set_bg(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()
    bg_style = f"""
    <style>
    .stApp {{
        background-image: url("data:image/webp;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    /* Center main container */
    .main {{
        display: flex;
        flex-direction: column;
        align-items: center;
    }}

    /* Black card for title */
    .hero-card {{
        background-color: rgba(0, 0, 0, 0.85);
        padding: 40px;
        border-radius: 15px;
        text-align: center;
        width: 80%;
        margin-top: 60px;
        margin-bottom: 30px;
    }}

    .hero-title {{
        color: white;
        font-size: 36px;
        font-weight: bold;
    }}

    .hero-sub {{
        color: white;
        font-size: 20px;
        margin-top: 10px;
    }}

    /* Dashboard glass box */
    .dashboard-box {{
        background-color: rgba(0, 0, 0, 0.75);
        padding: 30px;
        border-radius: 15px;
        width: 85%;
        color: white;
    }}

    label {{
        color: white !important;
    }}

    .stMarkdown, .stText {{
        color: white !important;
    }}

    </style>
    """
    st.markdown(bg_style, unsafe_allow_html=True)

# ---- SET YOUR BACKGROUND IMAGE FILE NAME HERE ----
set_bg("Download image.webp")

# ---------------- LOAD MODEL ----------------
model = joblib.load("credit_risk_model.joblib")

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# ================= HOME PAGE =================
if st.session_state.page == "home":

    st.markdown("""
        <div class="hero-card">
            <div class="hero-title">
                SME Loan Risk Intelligence System
            </div>
            <div class="hero-sub">
                AI-Based Credit Default Prediction
            </div>
        </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Enter Dashboard"):
        st.session_state.page = "dashboard"

# ================= DASHBOARD =================
elif st.session_state.page == "dashboard":

    st.markdown("""
        <div class="dashboard-box">
        <h2>📊 Credit Risk Prediction Dashboard</h2>
        </div>
    """, unsafe_allow_html=True)

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.markdown("<br>", unsafe_allow_html=True)

    # -------- INPUTS --------
    income = st.number_input("Annual Income", value=50000.0)
    emp_length = st.number_input("Employment Length (Years)", value=5.0)
    loan_amnt = st.number_input("Loan Amount", value=10000.0)
    loan_int_rate = st.number_input("Interest Rate (%)", value=12.0)
    loan_percent_income = st.number_input("Loan Percent of Income", value=0.2)
    cred_hist = st.number_input("Credit History Length", value=5.0)
    previous_default = st.selectbox("Previous Default History", ["No", "Yes"])

    default_flag = 1 if previous_default == "Yes" else 0

    # -------- MODEL INPUT STRUCTURE --------
    input_data = pd.DataFrame([[
        30,
        income,
        emp_length,
        2,
        loan_amnt,
        loan_int_rate,
        loan_percent_income,
        cred_hist,
        0,0,1,
        0,0,0,1,0,
        default_flag
    ]])

    # -------- PREDICT --------
    if st.button("Predict Risk"):
        prob = model.predict_proba(input_data)[0][1]

        st.subheader("Default Probability:")
        st.write(f"{prob:.2%}")

        if prob < 0.3:
            st.success("Low Risk Applicant")
        elif prob < 0.6:
            st.warning("Medium Risk Applicant")
        else:
            st.error("High Risk Applicant")

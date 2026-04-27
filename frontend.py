import pickle
import pandas as pd
import streamlit as st

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def explain(data):
    issues = []

    if data["interest_rate"] > 36:
        issues.append("High interest rate")
    if data["late_fee"] > 1000:
        issues.append("High late fee")
    if data["billing_cycle"] < 25:
        issues.append("Short billing cycle")
    if data["minimum_payment"] > 10:
        issues.append("High minimum payment")
    if data["disclosure_provided"] == 0:
        issues.append("No disclosure")

    return issues if issues else ["Looks compliant"]

st.title("Credit Card Compliance Checker")

interest_rate = st.number_input("Interest Rate (%)", min_value=0.0, step=0.1)
late_fee = st.number_input("Late Payment Fee (₹)", min_value=0.0, step=100.0)
annual_fee = st.number_input("Annual Fee (₹)", min_value=0.0, step=100.0)
billing_cycle = st.number_input("Billing Cycle (days)", min_value=1, step=1)
minimum_payment = st.number_input("Minimum Payment (%)", min_value=0.0, step=0.1)
disclosure = st.selectbox("Disclosure Provided", ["Yes", "No"])

disclosure_value = 1 if disclosure == "Yes" else 0

if st.button("Check Compliance"):
    data = {
        "interest_rate": interest_rate,
        "late_fee": late_fee,
        "annual_fee": annual_fee,
        "billing_cycle": billing_cycle,
        "minimum_payment": minimum_payment,
        "disclosure_provided": disclosure_value
    }

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0]

    label = "Compliant" if prediction == 1 else "Non-Compliant"
    confidence = round(max(probability) * 100, 2)

    st.subheader(f"Prediction: {label}")
    st.write(f"Confidence: {confidence}%")

    st.subheader("Rule-Level Insights")
    for issue in explain(data):
        st.write(f"- {issue}")
import joblib
import pandas as pd
import streamlit as st

bundle = joblib.load("risk_model.joblib")
model = bundle["model"]
features = bundle["features"]
cats = bundle["categories"]

st.title("Loan default risk calculator")
st.caption("LightGBM model trained on Lending Club loans, 2007-2016.")

defaults = {
    "loan_amnt": (1000.0, 40000.0, 10000.0),
    "int_rate": (5.0, 31.0, 13.0),
    "annual_inc": (10000.0, 500000.0, 60000.0),
    "dti": (0.0, 60.0, 17.0),
    "fico_range_low": (660.0, 850.0, 690.0),
    "emp_years": (0.0, 10.0, 5.0),
}

values = {}
for f in features:
    if f == "term_months":
        values[f] = st.selectbox("Term (months)", [36, 60])
    elif f in cats:
        values[f] = st.selectbox(f, cats[f])
    elif f in defaults:
        lo, hi, d = defaults[f]
        values[f] = st.number_input(f, min_value=lo, max_value=hi, value=d)
    else:
        values[f] = st.number_input(f, value=0.0)

if st.button("Predict"):
    X = pd.DataFrame([values])
    for c in cats:
        X[c] = pd.Categorical(X[c], categories=cats[c])
    p = model.predict_proba(X[features])[0, 1]
    st.metric("Predicted default probability", f"{p:.1%}")

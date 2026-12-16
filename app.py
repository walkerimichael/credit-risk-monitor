import joblib
import pandas as pd
import streamlit as st

bundle = joblib.load("risk_model.joblib")
model = bundle["model"]
features = bundle["features"]
cats = bundle["categories"]

st.title("Loan default risk calculator")
st.caption("LightGBM model trained on Lending Club loans, 2007-2016.")

values = {}
for f in features:
    if f in cats:
        values[f] = st.selectbox(f, cats[f])
    else:
        values[f] = st.number_input(f, value=0.0)

if st.button("Predict"):
    X = pd.DataFrame([values])
    for c in cats:
        X[c] = pd.Categorical(X[c], categories=cats[c])
    p = model.predict_proba(X[features])[0, 1]
    st.metric("Predicted default probability", f"{p:.1%}")

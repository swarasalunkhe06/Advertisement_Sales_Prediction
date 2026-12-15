import streamlit as st

# Numbers learned by your model in the notebook
INTERCEPT = 3.254097114418883
COEF_TV = 0.0437726
COEF_RADIO = 0.19343299
COEF_NEWSPAPER = -0.00222879

st.title("Sales Prediction App")

tv = st.number_input("TV budget", 0.0, 300.0, 150.0)
radio = st.number_input("Radio budget", 0.0, 50.0, 23.0)
newspaper = st.number_input("Newspaper budget", 0.0, 114.0, 30.0)

if st.button("Predict"):
    prediction = (INTERCEPT + COEF_TV * tv
                  + COEF_RADIO * radio + COEF_NEWSPAPER * newspaper)
    st.success(f"Predicted sales: {prediction:.2f}")

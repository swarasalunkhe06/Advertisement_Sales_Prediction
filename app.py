import pickle
import pandas as pd
import streamlit as st

model = pickle.load(open("model.pkl", "rb"))

st.title("Sales Prediction App")

tv = st.number_input("TV budget", 0.0, 300.0, 150.0)
radio = st.number_input("Radio budget", 0.0, 50.0, 23.0)
newspaper = st.number_input("Newspaper budget", 0.0, 114.0, 30.0)

if st.button("Predict"):
    new_data = pd.DataFrame({"TV": [tv], "radio": [radio], "newspaper": [newspaper]})
    prediction = model.predict(new_data)[0]
    st.success(f"Predicted sales: {prediction:.2f}")

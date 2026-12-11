import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="wine Quality",
    page_icon="🍷"
)
@st.cache_resource

def load_model():
    return joblib.load("wine-Quality-Red.pkl")
model=load_model()
st.title("Wine Quality check")
with st.form("inputs"):
    col1,col2=st.columns(2)
    with col1:
        fixed=st.number_input("fixed acidity",max_value=16,min_value=3)
        volatile=st.number_input("Volatile acidity",max_value=2,min_value=0)
        chlorides=st.slider("Chlorides",max_value=2)
        freesul=st.number_input("Free sulphur",max_value=100)
        ph=st.slider("Ph value",max_value=5)
        sulphates=st.slider("sulphates",max_value=3)
    with col2:
    #citric acid	residual sugar	chlorides	free sulfur dioxide	total sulfur dioxide	density	pH	sulphates	alcohol
        citric=st.number_input("Citric Acid:",max_value=1,min_value=0)
        residual=st.number_input("Residual Sugar:",max_value=16,min_value=0)
        total_so2=st.number_input("total so2:",max_value=300)
        density=st.slider("Density:",max_value=2)
        alcohol=st.number_input("Alcohol:",max_value=15)


    submit=st.form_submit_button("form submitted successfully")

if submit:
    data=pd.DataFrame([{
        'fixed acidity':fixed,
        'volatile acidity':volatile,
        'citric acid':citric,
        'residual sugar':residual,
        'chlorides':chlorides,
        'free sulfur dioxide':freesul,
        'total sulfur dioxide':total_so2,
        'density':density,
        'pH':ph,
        'sulphates':sulphates,
        'alcohol':alcohol
    }])

    prediction=model.predict(data)

    if prediction==1:
        st.success("good quality")
    else:
        st.warning("bad quality")
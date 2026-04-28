import streamlit as st
import pandas as pd

# Get user input

def user_input_feats():
    """_summary_
    Retireve values of each feature from user input
    """
    with st.sidebar:
        preg = st.slider('Preg', 0.0, 17.0, 7.9)
        plas = st.slider('Plas', 0.0, 199.0, 90.0)
        pres = st.slider('Pres', 0.0, 122.0, 50.0)
        skin = st.slider('Skin', 0.0, 99.0, 30.0)
        test = st.slider('Test', 0.0, 850.0, 127.0)
        mass = st.slider('Mass', 0.0, 67.0, 36.0)
        pedi = st.slider('Pedi', 0.1, 2.4, 0.5)
        age = st.slider('Age', 21, 85, 42)
        
        data = {
            "preg": preg,
            "plas": plas,
            "pres": pres,
            "skin": skin,
            "test": test,
            "mass": mass,
            "pedi": pedi,
            "age": age
        }
        return data
import streamlit as st
import numpy as np
import pickle

with open("iris_dataset.pkl",'rb') as f:
    model = pickle.load(f)

st.title("Iris Flower Prediction")

speal_length = st.slider("Speal length(cm)",4.0,8.0)
speal_width = st.slider("Speal width(cm)",4.0,8.0)
petal_length = st.slider("petal length(cm)",4.0,8.0)
petal_width = st.slider("petal width(cm)",4.0,8.0)
petal_freq = st.slider("petal_freq(hz)",4.0,9.0)
if st.button("Prediction"):
    input_data = np.array([[speal_length,speal_width ,petal_length,petal_width,petal_freq ]])
    prediction = model.predict(input_data)
    species = ['setosa','Versioncolor','Virginica']
    st.success(f"Predicted Iris Species:{species[prediction[0]]}")

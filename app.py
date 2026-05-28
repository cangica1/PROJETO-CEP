import streamlit as st
from ferramentas import buscar_cep
import pandas as pd

st.sidebar.image("logo.png")
st.sidebar.title("CEP Aladin")
cep= st.sidebar.text_input("digite o CEP que deseja consultar:")

if st.sidebar.button("consultar"):
    dados= buscar_cep(cep)
    lat= float(dados.get("lat"))
    lng =float(dados.get("lng"))
    
    coordenadas= pd.DataFrame({"latitude": [lat],"longitude":[lng]})
    
    st.map(coordenadas, zoom = 15, color="#5600F5A4")


    st.json(dados)
    
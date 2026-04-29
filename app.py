import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.title("📊 Collecte des prix à Yaoundé")

FILE = "data.csv"

if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Date", "Quartier", "Produit", "Prix"])
    df.to_csv(FILE, index=False)

with st.form("form"):
    quartier = st.selectbox("Quartier", ["Mokolo", "Biyem-Assi", "Melen"])
    produit = st.selectbox("Produit", ["Riz", "Huile", "Pain"])
    prix = st.number_input("Prix FCFA", min_value=100)

    submit = st.form_submit_button("Envoyer")

if submit:
    new_data = pd.DataFrame([[datetime.now(), quartier, produit, prix]],
                            columns=["Date", "Quartier", "Produit", "Prix"])
    new_data.to_csv(FILE, mode='a', header=False, index=False)
    st.success("Données enregistrées !")

st.subheader("Analyse")

try:
    data = pd.read_csv(FILE)
    st.dataframe(data)
    st.bar_chart(data.groupby("Produit")["Prix"].mean())
except:
    st.write("Pas encore de données")

import plotly.express as px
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

st.subheader(" Analyse avancée des données")

try:
    data = pd.read_csv(FILE)

    if len(data) > 0:

        #  FILTRES
        st.sidebar.header("Filtres")

        quartier_filtre = st.sidebar.multiselect(
            "Choisir quartier",
            options=data["Quartier"].unique(),
            default=data["Quartier"].unique()
        )

        produit_filtre = st.sidebar.multiselect(
            "Choisir produit",
            options=data["Produit"].unique(),
            default=data["Produit"].unique()
        )

        filtered_data = data[
            (data["Quartier"].isin(quartier_filtre)) &
            (data["Produit"].isin(produit_filtre))
        ]

        filtered_data = filtered_data.copy()

        st.write("### Données filtrées")
        st.dataframe(filtered_data)

        #  Graphique 1 : Barres
        fig1 = px.bar(
            filtered_data.groupby("Produit")["Prix"].mean().reset_index(),
            x="Produit", y="Prix",
            title="Prix moyen par produit"
        )
        st.plotly_chart(fig1)

        #  Graphique 2 : Évolution
        filtered_data["Date"] = pd.to_datetime(filtered_data["Date"])

        fig2 = px.line(
            filtered_data,
            x="Date", y="Prix", color="Produit",
            title="Évolution des prix"
        )
        st.plotly_chart(fig2)

        #  Graphique 3 : Camembert
        fig3 = px.pie(
            filtered_data,
            names="Produit",
            title="Répartition des produits"
        )
        st.plotly_chart(fig3)

        #  Graphique 4 : Boxplot
        fig4 = px.box(
            filtered_data,
            x="Produit", y="Prix",
            title="Distribution des prix"
        )
        st.plotly_chart(fig4)

    else:
        st.info("Pas encore de données")

except:
    st.warning("Erreur de lecture des données")

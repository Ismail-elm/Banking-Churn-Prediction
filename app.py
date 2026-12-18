import streamlit as st
import requests

st.title("Prédicteur de Churn Bancaire")
st.write("Entrez les informations du client pour estimer son risque de départ.")

# --- Formulaire ---
CreditScore = st.number_input("Credit Score", min_value=300, max_value=900, value=650)
Geography = st.selectbox("Pays", ["France", "Germany", "Spain"])
Gender = st.selectbox("Genre", ["Male", "Female"])
Age = st.number_input("Âge", min_value=18, max_value=100, value=35)
Tenure = st.number_input("Ancienneté (années)", min_value=0, max_value=20, value=3)
Balance = st.number_input("Solde du compte", min_value=0.0, value=50000.0)
NumOfProducts = st.number_input("Nombre de produits", min_value=1, max_value=4, value=1)
HasCrCard = st.selectbox("Possède une carte de crédit ?", ["Oui", "Non"])
IsActiveMember = st.selectbox("Membre actif ?", ["Oui", "Non"])
EstimatedSalary = st.number_input("Salaire estimé", min_value=0.0, value=50000.0)

# --- Bouton de prédiction ---
if st.button("Prédire le risque de churn"):
    payload = {
        "CreditScore": CreditScore,
        "Geography": Geography,
        "Gender": Gender,
        "Age": Age,
        "Tenure": Tenure,
        "Balance": Balance,
        "NumOfProducts": NumOfProducts,
        "HasCrCard": 1 if HasCrCard == "Oui" else 0,
        "IsActiveMember": 1 if IsActiveMember == "Oui" else 0,
        "EstimatedSalary": EstimatedSalary
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=payload)

    if response.status_code == 200:
        result = response.json()
        proba = result["churn_probability"]
        prediction = result["prediction"]

        st.subheader("Résultat")
        st.write(f"Probabilité de churn : **{proba:.1%}**")

        if prediction == 1:
            st.error("⚠️ Ce client est à risque de départ.")
        else:
            st.success("✅ Ce client est probablement fidèle.")
    else:
        st.error(f"Erreur lors de l'appel à l'API : {response.status_code}")
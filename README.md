# Banking churn prediction

Prédiction du départ (churn) des clients d'une banque à partir du dataset public **Churn Modelling** (10 000 clients).

## Contenu

| Fichier | Rôle |
|---|---|
| `project.ipynb` | Exploration des données, entraînement et comparaison des modèles |
| `Churn_Modelling.db` | Données (SQLite, table `Customers`) |
| `churn_model.pkl` | Modèle entraîné (scikit-learn, chargé avec `joblib`) |
| `api.py` | API FastAPI qui expose le modèle (`POST /predict`) |
| `app.py` | Interface Streamlit qui appelle l'API |

## Installation

```bash
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/macOS : source venv/bin/activate)
pip install -r requirements.txt
```

## Lancer l'application

1. Démarrer l'API :
   ```bash
   uvicorn api:app --reload
   ```
2. Dans un autre terminal, démarrer l'interface :
   ```bash
   streamlit run app.py
   ```

L'API renvoie la probabilité de churn et une prédiction (client à risque si probabilité ≥ 0,35).

### Exemple de requête

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{"CreditScore":650,"Geography":"France","Gender":"Male","Age":35,"Tenure":3,"Balance":50000,"NumOfProducts":1,"HasCrCard":1,"IsActiveMember":1,"EstimatedSalary":50000}'
```

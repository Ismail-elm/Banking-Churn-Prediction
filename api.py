from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Chargement du modèle une seule fois au démarrage
model = joblib.load("churn_model.pkl")
app = FastAPI()

class CustomerData(BaseModel):
    CreditScore: int
    Geography: str
    Gender: str
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int
    IsActiveMember: int
    EstimatedSalary: float

def transform_geography(text):
    if text == 'Spain':
        return (0,1)
    elif text == 'Germany':
        return (1,0)
    else:
        return (0,0)
    
def transform_gender(text):
    if text == 'Male':
        return 1
    else:
        return 0
    
@app.post("/predict")
def predict(data: CustomerData):
    # Transformation des données d'entrée
    geography_transformed = transform_geography(data.Geography)
    gender_transformed = transform_gender(data.Gender)
    input_data = pd.DataFrame({
        "CreditScore": [data.CreditScore],
        "Age": [data.Age],
        "Tenure": [data.Tenure],
        "Balance": [data.Balance],
        "NumOfProducts": [data.NumOfProducts],
        "HasCrCard": [data.HasCrCard],
        "IsActiveMember": [data.IsActiveMember],
        "EstimatedSalary": [data.EstimatedSalary],
        "Geography_Germany": [geography_transformed[0]],
        "Geography_Spain": [geography_transformed[1]],
        "Gender_Male": [gender_transformed]
    })
    proba = model.predict_proba(input_data)[:, 1][0]
    prediction = 1 if proba >= 0.35 else 0
    
    return {
        "churn_probability": proba,
        "prediction": prediction
    }


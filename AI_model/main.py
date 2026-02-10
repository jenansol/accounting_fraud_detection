from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("fraud_model.pkl")

class InvoiceFeatures(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(data: InvoiceFeatures):
    X = np.array([data.features])
    score = model.decision_function(X)[0]
    risk = (1 - score) * 100

    return {
        "risk_score": round(risk, 2),
        "is_fraud": risk > 80
    }


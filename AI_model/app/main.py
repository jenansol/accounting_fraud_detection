from fastapi import FastAPI
from app.schemas import InvoiceData
from app.services import predict_invoice

app = FastAPI(title="Odoo Fraud Detection API")

@app.get("/")
def home():
    return {"status": "Fraud API Running"}

@app.post("/predict")
def predict(data: InvoiceData):
    result = predict_invoice(data)
    return result

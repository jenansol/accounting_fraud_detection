import pandas as pd
from app.model_loder import get_model
from core.feature_engineering import create_features

model = get_model()

def predict_invoice(invoice_data):

    # convert API request to dataframe
    df = pd.DataFrame([invoice_data.dict()])

    features = create_features(df)

    # predict anomaly score
    score = model.decision_function(features)[0]
    prediction = model.predict(features)[0]

    # convert to risk score
    normalized_score = max(0, min(1, 1 - score))
    risk_score = int(normalized_score * 100)

    fraud_flag = 1 if prediction == -1 else 0

    return {
        "risk_score": risk_score,
        "fraud_flag": fraud_flag
    }

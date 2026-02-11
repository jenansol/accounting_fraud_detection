import joblib


MODEL_PATH = "trained_model/fraud_model.pkl"

model = joblib.load(MODEL_PATH)

def get_model():
    return model

from sklearn.ensemble import IsolationForest
import joblib
from ..app.dataset_builder import build_training_dataset

def train_model():

    X = build_training_dataset()

    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,
        random_state=42
    )

    model.fit(X)

    joblib.dump(model, "../trained_model/fraud_model.pkl")

    print("Model trained and saved.")

if __name__ == "__main__":
    train_model()

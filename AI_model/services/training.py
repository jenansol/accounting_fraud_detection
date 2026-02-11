# this should include the trained AI model then I should save as pki
# I am wondering if I should use unsupervised learning as the data imported from odoo are not labelled
# initially my idea is to use isolation for numeric data fom invoices and ANN
# see this https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html
# How can extract the data from odoo (use an API to read the records directly? or what  and which the features I should look at it for the classification?? the money ? the customer behavior?



from sklearn.ensemble import IsolationForest
import joblib
from core.dataset_builder import build_training_dataset



def train_model():

    X = build_training_dataset()

    model = IsolationForest(
        n_estimators=200,
        contamination=0.02,
        random_state=42
    )

    model.fit(X)

    joblib.dump(model, "trained_model/fraud_model.pkl")

    print("Model trained and saved.")

if __name__ == "__main__":
    train_model()

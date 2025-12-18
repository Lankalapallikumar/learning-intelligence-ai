import joblib

model = joblib.load("models/completion_model.pkl")

def predict_completion(X):
    return model.predict_proba(X)[:, 1]

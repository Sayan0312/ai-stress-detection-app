import joblib
from utils.preprocess import clean_text

# Load model once
data = joblib.load("model/stress_model_complete.pkl")

model = data["model"]
vectorizer = data["vectorizer"]

def predict_stress(text):
    cleaned = clean_text(text)
    vectorized = vectorizer.transform([cleaned])

    prediction = model.predict(vectorized)[0]
    prob = model.predict_proba(vectorized).max()

    return prediction, prob
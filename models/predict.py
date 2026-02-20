import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "fraud_model.pkl"

model = joblib.load(MODEL_PATH)

def predict_fraud(amount: float) -> int:

    prediction = model.predict([[amount]])

    return int(prediction[0])
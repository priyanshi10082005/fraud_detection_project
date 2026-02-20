import numpy as np
import joblib
from sklearn.ensemble import IsolationForest

np.random.seed(42)

normal = np.random.normal(500, 100, (1000, 1))
fraud = np.random.normal(5000, 1000, (50, 1))

X = np.vstack([normal, fraud])

model = IsolationForest(contamination=0.05, random_state=42)

model.fit(X)

joblib.dump(model, "models/fraud_model.pkl")

print("Model trained successfully")
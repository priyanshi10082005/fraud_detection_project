import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression

# Generate synthetic data
np.random.seed(42)

# Normal transactions
normal = np.random.normal(500, 100, 1000)

# Fraud transactions
fraud = np.random.normal(5000, 1000, 100)

# Combine
X = np.concatenate([normal, fraud]).reshape(-1, 1)

# Labels: 0 = normal, 1 = fraud
y = np.array([0]*1000 + [1]*100)

# Train Logistic Regression
model = LogisticRegression()

model.fit(X, y)

# Save model
joblib.dump(model, "models/fraud_model.pkl")

print("Model trained successfully")
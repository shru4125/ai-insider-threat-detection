import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load data
data = pd.read_csv("user_data.csv")

# Select only useful columns
X = data[["login_time", "files_accessed"]]

# Train AI model
model = IsolationForest(contamination=0.2)
model.fit(X)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained and saved!")

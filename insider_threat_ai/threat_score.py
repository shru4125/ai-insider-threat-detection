import pandas as pd
import joblib

# Load model
model = joblib.load("model.pkl")

# Load user data
data = pd.read_csv("user_data.csv")

# Select same columns used in training
X = data[["login_time", "files_accessed"]]

# Predict threat
data["Threat_Prediction"] = model.predict(X)

# Convert -1 to Threat and 1 to Normal
data["Threat_Prediction"] = data["Threat_Prediction"].apply(
    lambda x: "Threat" if x == -1 else "Normal"
)

# Save results
data.to_csv("threat_results.csv", index=False)

print("Threat scoring completed!")

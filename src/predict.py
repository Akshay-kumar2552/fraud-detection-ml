import pickle
import pandas as pd

# Load model
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

# Load feature names
with open("models/features.pkl", "rb") as f:
    feature_names = pickle.load(f)

def predict(input_dict):
    
    # Convert input to DataFrame
    df = pd.DataFrame([input_dict])
    
    # Apply same encoding
    df = pd.get_dummies(df)
    
    # Align columns with training data
    df = df.reindex(columns=feature_names, fill_value=0)
    
    return model.predict(df)

# Example input
sample = {
    "amount": 1000,
    "transaction_hour": 12,
    "foreign_transaction": 0,
    "location_mismatch": 0,
    "device_trust_score": 0.8,
    "velocity_last_24h": 2,
    "cardholder_age": 30,
    "merchant_category": "Food"
}

print(predict(sample))
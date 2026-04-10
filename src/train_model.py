from preprocess import load_data, preprocess_data
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load & preprocess
df = load_data()
X_train, X_test, y_train, y_test = preprocess_data(df)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)
    
import pickle

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save feature names
with open("models/features.pkl", "wb") as f:
    pickle.dump(X_train.columns.tolist(), f)

print("Model trained and saved!")
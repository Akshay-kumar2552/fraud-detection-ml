import pandas as pd
from sklearn.model_selection import train_test_split

def load_data():
    df = pd.read_csv("data/credit_card_fraud_10k.csv")
    return df

def preprocess_data(df):

    
    # HANDLE CATEGORICAL DATA
    
    df = pd.get_dummies(df, drop_first=True)

  
    # SPLIT FEATURES & TARGET
    
    X = df.drop("is_fraud", axis=1)
    y = df["is_fraud"]

    
    # TRAIN TEST SPLIT
    
    return train_test_split(X, y, test_size=0.2, random_state=42)


# CALL FUNCTIONS (ADD THIS PART)

if __name__ == "__main__":
    df = load_data()
    X_train, X_test, y_train, y_test = preprocess_data(df)
    
    print("✅ Data loaded successfully")
    print("Training data shape:", X_train.shape)
    print("Testing data shape:", X_test.shape)
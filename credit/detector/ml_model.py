import pandas as pd
import joblib
import os

model_path = os.path.join(os.path.dirname(__file__), 'isolation_forest_model.pkl')
enc_path = os.path.join(os.path.dirname(__file__), 'label_encoders.pkl')

model = joblib.load(model_path)
encoders = joblib.load(enc_path)

def detect_fraud(file_path):
    df = pd.read_csv(file_path)
    df_original = df.copy()

    df.drop(columns=["TransactionID", "Date"], inplace=True)

    for col in ["Description", "Merchant"]:
        le = encoders[col]
        df[col] = le.transform(df[col])

    preds = model.predict(df)
    df_original["Prediction"] = ["Fraud" if p == -1 else "Legit" for p in preds]

    return df_original

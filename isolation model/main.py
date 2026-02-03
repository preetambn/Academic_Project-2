import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import LabelEncoder
import joblib

df = pd.read_csv("synthetic_bank_transactions.csv")

df.drop(columns=["TransactionID", "Date"], inplace=True)

encoders = {}
for col in ["Description", "Merchant"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

X = df.drop("Label", axis=1)

model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
model.fit(X)

joblib.dump(model, "isolation_forest_model.pkl")
joblib.dump(encoders, "label_encoders.pkl")

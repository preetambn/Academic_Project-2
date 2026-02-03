import pandas as pd
import joblib

model = joblib.load("isolation_forest_model.pkl")
encoders = joblib.load("label_encoders.pkl")

df = pd.read_csv("test statement.csv")
df_original = df.copy()  

df.drop(columns=["TransactionID", "Date"], inplace=True)

for col in ["Description", "Merchant"]:
    le = encoders[col]
    df[col] = le.transform(df[col])

predictions = model.predict(df)
df_original["Predicted_Label"] = ["Fraud" if p == -1 else "Legit" for p in predictions]

print(df_original[["Amount", "Description", "Merchant", "Predicted_Label"]].head(20))

df_original.to_csv("fraud_predictions.csv", index=False)

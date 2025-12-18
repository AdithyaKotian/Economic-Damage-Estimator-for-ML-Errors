import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("data/transactions.csv")

X = df[["amount", "account_age_days", "transactions_last_24h"]]
y = df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

model = LogisticRegression()
model.fit(X_train, y_train)

probs = model.predict_proba(X_test)[:, 1]

results = X_test.copy()
results["actual"] = y_test.values
results["probability"] = probs

results.to_csv("data/predictions.csv", index=False)
print("Model predictions saved")

import numpy as np
import pandas as pd

np.random.seed(42)

n = 5000

data = pd.DataFrame({
    "amount": np.random.randint(100, 50000, n),
    "account_age_days": np.random.randint(10, 3000, n),
    "transactions_last_24h": np.random.randint(1, 20, n)
})

# Ground truth fraud logic
data["is_fraud"] = (
    (data["amount"] > 30000).astype(int) +
    (data["transactions_last_24h"] > 10).astype(int)
) >= 1

data["is_fraud"] = data["is_fraud"].astype(int)

data.to_csv("data/transactions.csv", index=False)
print("Transaction data generated")

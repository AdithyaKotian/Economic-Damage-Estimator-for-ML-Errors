import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/predictions.csv")

FP_COST = 500
FN_COST = 10000

thresholds = np.arange(0.1, 0.9, 0.05)
losses = []

for t in thresholds:
    df["predicted"] = (df["probability"] >= t).astype(int)

    FP = ((df["predicted"] == 1) & (df["actual"] == 0)).sum()
    FN = ((df["predicted"] == 0) & (df["actual"] == 1)).sum()

    total_loss = FP * FP_COST + FN * FN_COST
    losses.append(total_loss)

# Plot
plt.plot(thresholds, losses)
plt.xlabel("Decision Threshold")
plt.ylabel("Daily Financial Loss (₹)")
plt.title("Loss vs Threshold")
plt.savefig("outputs/loss_vs_threshold.png")
plt.close()

best_threshold = thresholds[np.argmin(losses)]

print("Best Threshold:", best_threshold)
print("Minimum Daily Loss: ₹", min(losses))

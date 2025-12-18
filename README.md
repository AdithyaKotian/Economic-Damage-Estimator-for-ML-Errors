# Economic Damage Estimator for ML Errors

## Problem Statement
Machine learning models are commonly evaluated using accuracy, precision, and recall.  
However, in real business systems, different types of errors cause **different financial losses**.

This project demonstrates how to evaluate an ML model based on **economic impact**, not accuracy, and how to select a **business-optimal decision threshold**.

---

## Why Accuracy Is Misleading
Accuracy treats all errors equally, which is unrealistic in production systems.

For example:
- Missing a fraudulent transaction can result in a **large direct financial loss**
- Incorrectly blocking a legitimate transaction causes **smaller operational or customer-experience loss**

Two models with the same accuracy can lead to **very different business outcomes**.  
Therefore, accuracy alone is not a reliable metric for decision-making.

---

## Business Meaning of ML Errors

### False Positive (FP)
- A legitimate transaction is incorrectly flagged as fraud
- Business impact:
  - Customer dissatisfaction
  - Support and operational costs
- Estimated loss per case: **₹500**

### False Negative (FN)
- A fraudulent transaction is missed by the model
- Business impact:
  - Direct financial loss
  - Potential regulatory and trust issues
- Estimated loss per case: **₹10,000**

Because false negatives are significantly more expensive, the model must be tuned to **minimize total financial damage**, not error count.

---

## Approach

1. Train a classification model that outputs **probability scores**
2. Evaluate multiple decision thresholds instead of using the default 0.5
3. For each threshold:
   - Calculate false positives and false negatives
   - Convert errors into monetary loss using a cost matrix
4. Compare total loss across thresholds
5. Select the threshold that produces the **minimum financial loss**

---

## Why Threshold Tuning Matters
Changing the decision threshold directly affects:
- Number of false positives
- Number of false negatives
- Total financial loss

The default threshold (0.5) is often **not optimal** from a business perspective.

This project shows that a slightly lower threshold can:
- Increase false positives marginally
- Reduce false negatives significantly
- Result in a much lower total loss

---

## Final Business-Optimal Decision
The optimal threshold is chosen based on **minimum total financial loss**, not maximum accuracy.

Key observations:
- Best threshold ≠ 0.5
- Financial loss varies significantly across thresholds
- Business-optimal decision reduces expected daily loss substantially

The selected threshold minimizes the combined cost of false positives and false negatives.

---

## Outputs
- `outputs/loss_vs_threshold.png`  
  Visualizes how financial loss changes with decision threshold

- `outputs/loss_breakdown_by_threshold.csv`  
  Detailed breakdown of errors and monetary loss for each threshold

---

## Key Takeaway
> Machine learning systems should be optimized for **business impact**, not just predictive accuracy.

This project demonstrates how to translate ML predictions into **financially sound decisions**, which is critical for real-world deployments.

---

## Limitations
- Cost values are assumed and may vary across businesses
- Data is synthetically generated
- Real-world systems would also consider long-term and reputational costs

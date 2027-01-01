"""
Day 87: Time Series Basics
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(87)
df = pd.DataFrame({
    "age": rng.integers(18, 65, 40),
    "income": rng.normal(60000, 18000, 40).round(0),
    "spend": rng.normal(22000, 9000, 40).round(0),
})
df.loc[3, "income"] = 480000   # deliberate outlier
df.loc[7, "spend"] = None      # deliberate missing value

print("Topic: Time Series Basics")
print("Shape:", df.shape)
print(df.describe().round(1))
print("\nMissing values:\n", df.isna().sum())
q1, q3 = df["income"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = df[(df["income"] < q1 - 1.5 * iqr) | (df["income"] > q3 + 1.5 * iqr)]
print("\nIncome outliers by IQR rule:", len(outliers))
print("Correlation income vs spend:", round(df["income"].corr(df["spend"]), 3))

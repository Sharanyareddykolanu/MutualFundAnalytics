
"""
File Name: 01_clean_performance.py

Purpose:
Clean and preprocess the mutual fund performance dataset
before analysis.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/07_scheme_performance.csv")

# Convert return columns to numeric
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Flag negative Sharpe ratios
negative_sharpe = df[df["sharpe_ratio"] < 0]

print("Negative Sharpe Ratio Records:", len(negative_sharpe))

# Check expense ratio range (0.1% - 2.5%)
invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("Invalid Expense Ratio Records:", len(invalid_expense))

# Remove invalid expense ratio rows
df = df[
    (df["expense_ratio_pct"] >= 0.1) &
    (df["expense_ratio_pct"] <= 2.5)
]

# Save cleaned dataset
df.to_csv("data/processed/clean_performance.csv", index=False)

print("✅ clean_performance.csv created successfully!")
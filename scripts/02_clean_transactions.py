
"""
File Name: clean_transaction.py

Purpose:
Clean and preprocess the investor transaction dataset by removing
duplicate records, handling missing values, formatting dates,
and preparing the data for analysis and database loading.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/08_investor_transactions.csv")

# Convert transaction_date to datetime
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Standardize transaction_type
df["transaction_type"] = df["transaction_type"].str.strip().str.title()

# Keep only valid transaction types
valid_types = ["Sip", "Lumpsum", "Redemption"]
df = df[df["transaction_type"].isin(valid_types)]

# Remove duplicate rows
before = len(df)
df = df.drop_duplicates()
after = len(df)

print("Duplicates Removed:", before - after)

# Validate amount > 0
invalid_amount = df[df["amount_inr"] <= 0]
print("Invalid Amount Records:", len(invalid_amount))

df = df[df["amount_inr"] > 0]

# Check KYC status
print("\nUnique KYC Status Values:")
print(df["kyc_status"].unique())

# Save cleaned dataset
df.to_csv("data/processed/clean_transactions.csv", index=False)

print("\n✅ clean_transactions.csv created successfully!")
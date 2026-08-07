
"""
01_clean_nav.py

Purpose:
Clean NAV data by removing duplicates and missing values.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd
df = pd.read_csv("data/raw/02_nav_history.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(by=["amfi_code", "date"])
df["nav"] = df.groupby("amfi_code")["nav"].ffill()
before = len(df)

df = df.drop_duplicates()

after = len(df)

print("Duplicates Removed:", before - after)
invalid_nav = df[df["nav"] <= 0]

print("Invalid NAV Records:", len(invalid_nav))

df = df[df["nav"] > 0]
df.to_csv("data/processed/clean_nav.csv", index=False)

print("clean_nav.csv created successfully!")
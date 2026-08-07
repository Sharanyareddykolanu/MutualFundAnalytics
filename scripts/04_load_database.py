
"""
File Name: 03_load_data.py

Purpose:
Load the cleaned datasets into the SQLite database for
analysis and reporting.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd
from sqlalchemy import create_engine

# Create SQLite database
engine = create_engine("sqlite:///bluestock_mf.db")

# Load cleaned datasets
fund_master = pd.read_csv("data/processed/01_fund_master.csv")
nav = pd.read_csv("data/processed/clean_nav.csv")
transactions = pd.read_csv("data/processed/clean_transactions.csv")
performance = pd.read_csv("data/processed/clean_performance.csv")

# Load into database
fund_master.to_sql("dim_fund", engine, if_exists="replace", index=False)
nav.to_sql("fact_nav", engine, if_exists="replace", index=False)
transactions.to_sql("fact_transactions", engine, if_exists="replace", index=False)
performance.to_sql("fact_performance", engine, if_exists="replace", index=False)

print("✅ All cleaned datasets loaded into bluestock_mf.db successfully!")
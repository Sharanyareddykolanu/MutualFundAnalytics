i
"""
File Name: validate.py

Purpose:
Validate the cleaned datasets by checking for missing
values, duplicate records, and data consistency.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
mport pandas as pd

# Load the datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Compare AMFI codes
missing_codes = fund_master[
    ~fund_master["amfi_code"].isin(nav_history["amfi_code"])
]

# Print the result
if missing_codes.empty:
    print("All AMFI codes in fund_master exist in nav_history.")
else:
    print("Missing AMFI Codes:")
    print(missing_codes[["amfi_code", "scheme_name"]])
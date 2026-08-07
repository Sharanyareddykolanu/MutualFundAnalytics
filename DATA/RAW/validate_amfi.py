"""
File Name: validate_amfi.py

Purpose:
Validate AMFI scheme data by checking the accuracy of scheme
codes, scheme names, and other details. This script ensures
that the mutual fund data is consistent and ready for analysis.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd

# Load the datasets
fund_master = pd.read_csv("data/raw/fund_master.csv")
nav_history = pd.read_csv("data/raw/nav_history.csv")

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
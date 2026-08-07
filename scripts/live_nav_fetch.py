"""
File Name: livenav_fetch.py

Purpose:
Fetch live Net Asset Value (NAV) data for selected mutual fund schemes
using the MFAPI (Mutual Fund API). The script retrieves the latest NAV
information and saves it for further analysis in the Mutual Fund
Analytics project.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import requests
import pandas as pd

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)

    data = response.json()

    df = pd.DataFrame(data["data"])

    df.to_csv(f"data/raw/{name}.csv", index=False)

    print(f"{name} downloaded successfully!")
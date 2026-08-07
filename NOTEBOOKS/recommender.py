
"""
File Name: recommender.py

Purpose:
Recommend suitable mutual funds based on the investor's
risk appetite and fund performance metrics.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd

funds = pd.read_csv("../data/processed/clean_performance.csv")

def recommend_funds(risk_appetite):
    filtered = funds[funds["risk_grade"].str.lower() == risk_appetite.lower()]

    top3 = filtered.sort_values(
        by="sharpe_ratio",
        ascending=False
    ).head(3)

    return top3[[
        "scheme_name",
        "fund_house",
        "risk_grade",
        "sharpe_ratio",
        "return_3yr_pct"
    ]]

if __name__ == "__main__":
    print(recommend_funds("Moderate"))
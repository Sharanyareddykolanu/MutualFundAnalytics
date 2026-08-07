
"""
File Name: data_ingestion.py

Purpose:
Read and import raw mutual fund datasets from CSV files into the
project. The script validates the input data and prepares it for
cleaning, transformation, and further analysis.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""
import pandas as pd
import os

folder = "data/raw"

files = os.listdir(folder)

for file in files:
    if file.endswith(".csv"):
        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("File:", file)
        print("Shape:", df.shape)
        
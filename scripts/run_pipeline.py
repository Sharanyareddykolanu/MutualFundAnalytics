"""
File Name: run_pipeline.py

Purpose:
Run all project scripts sequentially.

Author: Kolanu Sharanya Reddy
Internship: Bluestock Fintech
"""

import subprocess

scripts = [
    "data_ingestion.py",
    "validate_amfi.py",
    "live_nav_fetch.py",
    "02_clean_transactions.py",
    "03_clean_performance.py",
    "04_load_database.py"
]

for script in scripts:
    print(f"Running {script}...")
    result = subprocess.run(["python", script])

    if result.returncode != 0:
        print(f"Error while running {script}")
        break

print("Pipeline completed successfully.")
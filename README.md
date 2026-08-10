# Mutual Fund Analytics Capstone Project

## Bluestock Fintech Internship

**Author:** Kolanu Sharanya Reddy  
**Project:** Mutual Fund Analytics Capstone  
**Organization:** Bluestock Fintech

---

## 1. Project Overview

The Mutual Fund Analytics Capstone Project focuses on analyzing mutual fund data to understand fund performance, investment risk, investor behavior, and portfolio characteristics.

The project follows an end-to-end data analytics workflow starting from data ingestion and data cleaning to exploratory data analysis, financial performance analysis, risk analysis, investor analysis, fund recommendation, and dashboard development.

Python, Pandas, NumPy, Matplotlib, SQLite, Jupyter Notebook, and Power BI are used for data processing, analysis, visualization, and dashboard development.

The main goal of the project is to generate useful insights that help compare mutual funds based on returns, risk, performance, and investor suitability.

---

## 2. Project Objectives

The main objectives of this project are:

- Collect and organize mutual fund datasets.
- Clean and validate raw datasets.
- Build an ETL pipeline.
- Store processed data in a SQLite database.
- Perform exploratory data analysis.
- Calculate mutual fund performance metrics.
- Calculate risk and risk-adjusted performance metrics.
- Analyze investor transactions and SIP behavior.
- Perform investor cohort analysis.
- Analyze sector concentration risk.
- Build a fund recommendation model.
- Develop a Power BI dashboard.
- Generate meaningful findings and recommendations.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| SQLite | Database storage |
| Jupyter Notebook | Data analysis |
| Power BI | Interactive dashboard |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project repository |

---

## 4. Project Structure

```text
MUTUAL FUNDS ANALYTICS/
│
├── DATA/
├── DASHBOARDS/
├── NOTEBOOKS/
├── REPORTS/
├── SQL/
├── scripts/
├── run_pipeline.py
├── REQUIREMENTS.TXT
└── README.md
5. Folder Descriptions
DATA

Contains the raw, cleaned, and processed mutual fund datasets used in the project.

DASHBOARDS

Contains the Power BI dashboard and related dashboard files.

NOTEBOOKS

Contains Jupyter notebooks used for exploratory data analysis, performance analysis, risk analysis, and advanced analytics.

REPORTS

Contains the final project report and supporting documentation.

SQL

Contains SQL queries used for database analysis.

scripts

Contains the Python scripts used for data ingestion, validation, cleaning, database loading, performance analysis, and other project tasks.

run_pipeline.py

The master Python script used to execute the project pipeline.

REQUIREMENTS.TXT

Contains the Python libraries required to run the project.

README.md

Contains project documentation, setup instructions, ETL instructions, file descriptions, and dashboard instructions.

6. Data Sources

The project uses multiple mutual fund datasets, including:

Fund master information
Historical NAV data
AUM by fund house
Monthly SIP inflows
Category-wise inflows
Industry folio count
Scheme performance
Investor transactions
Portfolio holdings
Benchmark indices

The datasets are processed during the ETL pipeline before being used for analysis.

7. ETL Process

The project follows three main ETL stages.

Extract

The raw mutual fund CSV datasets are loaded into Python using Pandas.

Transform

The data is cleaned and processed by:

Removing duplicate records
Handling missing values
Correcting data types
Validating fund information
Cleaning transaction dates
Cleaning NAV values
Preparing data for analysis
Load

The processed datasets are loaded into the SQLite database for structured storage and further analysis.

The project database is:

bluestock_mf.db

8. Setup Instructions
Requirements

The project requires:

Python 3.x
VS Code
Jupyter Notebook
Power BI Desktop
Git
Install Python Libraries

Open the terminal in the project directory and run:

pip install -r REQUIREMENTS.TXT
9. How to Run the ETL Pipeline

The project contains a master script named:

run_pipeline.py

Open the terminal in the project root:

D:\MUTUAL FUNDS ANALYTICS

Then run:

python run_pipeline.py

The pipeline runs the required Python scripts in sequence.

The general workflow is:

Raw Data
   ↓
Data Ingestion
   ↓
Data Validation
   ↓
Data Cleaning
   ↓
Performance Processing
   ↓
SQLite Database
   ↓
Analysis
   ↓
Dashboard
10. Performance Analysis

The project calculates the following financial performance metrics:

Daily Returns
Annualized Return
CAGR
Annualized Volatility
Sharpe Ratio
Sortino Ratio
Alpha
Beta
Maximum Drawdown

These metrics are used to compare mutual funds based on their returns and risk.

11. Advanced Analytics

The project also includes advanced financial and investor analytics.

Risk Analysis
Value at Risk (VaR)
Conditional Value at Risk (CVaR)
Maximum Drawdown
Rolling 90-Day Sharpe Ratio
Investor Analysis
Investor cohort analysis
Average SIP amount
Total investment
Fund preferences
SIP continuation analysis
Sector Analysis

Sector concentration is analyzed using the Herfindahl-Hirschman Index (HHI).

Fund Recommendation

A simple recommendation model ranks funds according to investor risk appetite and risk-adjusted performance.

12. Dashboard

The project includes an interactive Power BI dashboard.

The dashboard provides analysis of:

Fund performance
Returns
Risk metrics
Investor behavior
SIP analysis
Fund comparison
Portfolio information
How to Open the Dashboard
Open the DASHBOARDS folder.
Locate the Power BI .pbix file.
Open the file using Microsoft Power BI Desktop.
Refresh the data if required.
Navigate through the dashboard pages to explore the analysis.
13. Project Outputs

The project generates:

Cleaned datasets
Performance analysis
CAGR analysis
Sharpe Ratio analysis
Sortino Ratio analysis
Alpha and Beta analysis
Maximum Drawdown analysis
VaR and CVaR analysis
Rolling Sharpe Ratio analysis
Sector concentration analysis
Investor cohort analysis
SIP analysis
Fund recommendation results
Power BI dashboard
14. Final Deliverables

The final project includes:

Final Report PDF
12-Slide Presentation
Python Scripts
Advanced Analytics Notebook
SQLite Database
Analysis outputs
Power BI Dashboard
README Documentation
15. Limitations
The analysis depends on the quality of the available datasets.
Historical performance does not guarantee future returns.
Risk calculations are based on historical data.
The recommendation model is a simple rule-based model.
Market conditions may change over time.
Dashboard results depend on the underlying data.
16. Future Improvements

Future improvements could include:

Real-time NAV updates
Machine learning-based fund recommendations
Advanced portfolio optimization
Automated dashboard refresh
Additional market indicators
More detailed investor segmentation
Automated deployment of the analytics pipeline
17. Conclusion

The Mutual Fund Analytics Capstone Project provides an end-to-end solution for analyzing mutual fund performance, risk, and investor behavior.

The project combines Python-based data processing, SQLite database management, financial analysis, advanced risk metrics, investor analytics, and Power BI visualization.

The final system provides a structured approach for comparing mutual funds and generating useful insights for investors.

18. Author

Kolanu Sharanya Reddy

Bluestock Fintech – Mutual Fund Analytics Capstone
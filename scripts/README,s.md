# Python Scripts

## Purpose

This folder contains the Python scripts used for data ingestion, validation, cleaning, database loading, and mutual fund analytics in the Bluestock Mutual Fund Analytics project.

The scripts form the main processing layer of the project and are used to prepare the data for analysis and dashboard development.

---

## Scripts

### 1. data_ingestion.py

**Purpose:**  
Loads and prepares the raw mutual fund datasets for further processing.

**Main tasks:**
- Read raw CSV files.
- Check available datasets.
- Prepare data for the ETL process.

---

### 2. live_nav_fetch.py

**Purpose:**  
Fetches the latest available Net Asset Value (NAV) information for selected mutual fund schemes.

**Main tasks:**
- Request NAV information.
- Process the received data.
- Store or prepare NAV data for analysis.

---

### 3. validate_amfi.py

**Purpose:**  
Validates mutual fund and AMFI-related information.

**Main tasks:**
- Validate AMFI codes.
- Check fund information.
- Identify invalid or missing records.

---

### 4. 02_clean_transactions.py

**Purpose:**  
Cleans investor transaction data.

**Main tasks:**
- Load transaction data.
- Handle missing values.
- Remove duplicate records.
- Validate transaction information.
- Prepare cleaned transaction data for analysis.

---

### 5. 03_clean_performance.py

**Purpose:**  
Cleans and prepares mutual fund performance data.

**Main tasks:**
- Process performance datasets.
- Validate performance values.
- Handle missing or incorrect data.
- Prepare performance data for analysis.

---

### 6. 04_load_database.py

**Purpose:**  
Loads the cleaned datasets into the SQLite database.

**Main tasks:**
- Connect to the SQLite database.
- Create or update database tables.
- Load processed datasets.
- Verify database loading.

---

## Execution Order

The scripts are generally used in the following workflow:

```text
Raw Data
   ↓
Data Ingestion
   ↓
AMFI Validation
   ↓
Data Cleaning
   ↓
Performance Processing
   ↓
Database Loading
   ↓
Analysis
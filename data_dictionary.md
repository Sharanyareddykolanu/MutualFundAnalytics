# Data Dictionary

## 1. 01_fund_master.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | Integer | Unique AMFI scheme code |
| fund_house | Text | Name of the fund house |
| scheme_name | Text | Mutual fund scheme name |
| category | Text | Fund category |
| sub_category | Text | Fund sub-category |
| plan | Text | Direct or Regular plan |
| fund_manager | Text | Fund manager name |
| risk_category | Text | Risk level |

---

## 2. clean_nav.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | Integer | AMFI scheme code |
| date | Date | NAV date |
| nav | Decimal | Net Asset Value |

---

## 3. clean_transactions.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| investor_id | Text | Investor ID |
| transaction_date | Date | Transaction date |
| amfi_code | Integer | AMFI scheme code |
| transaction_type | Text | SIP/Lumpsum/Redemption |
| amount_inr | Decimal | Transaction amount |
| state | Text | Investor state |
| city | Text | Investor city |
| payment_mode | Text | Payment method |
| kyc_status | Text | KYC verification status |

---

## 4. clean_performance.csv

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | Integer | AMFI scheme code |
| scheme_name | Text | Scheme name |
| return_1yr_pct | Decimal | 1-year return (%) |
| return_3yr_pct | Decimal | 3-year return (%) |
| return_5yr_pct | Decimal | 5-year return (%) |
| sharpe_ratio | Decimal | Sharpe Ratio |
| expense_ratio_pct | Decimal | Expense ratio (%) |
| aum_crore | Integer | Assets Under Management (₹ Crore) |
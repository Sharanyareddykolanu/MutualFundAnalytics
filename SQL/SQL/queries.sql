-- 1. Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV per month
SELECT strftime('%Y-%m', date) AS month,
       AVG(nav) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- 3. Total transaction amount by state
SELECT state,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- 4. Count transactions by transaction type
SELECT transaction_type,
       COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY transaction_type;

-- 5. Funds with expense ratio less than 1%
SELECT scheme_name,
       expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 6. Top 5 funds by 1-year return
SELECT scheme_name,
       return_1yr_pct
FROM fact_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 7. Average Sharpe Ratio
SELECT AVG(sharpe_ratio) AS average_sharpe_ratio
FROM fact_performance;

-- 8. Number of schemes by category
SELECT category,
       COUNT(*) AS total_schemes
FROM dim_fund
GROUP BY category;

-- 9. Number of verified KYC investors
SELECT kyc_status,
       COUNT(*) AS total
FROM fact_transactions
GROUP BY kyc_status;

-- 10. Average transaction amount
SELECT AVG(amount_inr) AS average_transaction_amount
FROM fact_transactions;
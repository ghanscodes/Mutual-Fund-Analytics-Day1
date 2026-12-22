
-- 1. Top 5 funds by AUM
SELECT d.scheme_name, p.aum_crore
FROM fact_performance p
JOIN dim_fund d ON p.amfi_code = d.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;

-- 2. Average NAV per month
SELECT strftime('%Y-%m', date) AS month,
       ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- 3. Monthly SIP year-on-year growth
SELECT month, yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;

-- 4. Transactions by state
SELECT state, COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- 5. Funds with expense ratio below 1%
SELECT d.scheme_name, p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund d ON p.amfi_code = d.amfi_code
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct;

-- 6. Top 5 fund houses by AUM
SELECT fund_house, SUM(aum_crore) AS total_aum
FROM fact_aum
WHERE date = (SELECT MAX(date) FROM fact_aum)
GROUP BY fund_house
ORDER BY total_aum DESC
LIMIT 5;

-- 7. Transaction amount by transaction type
SELECT transaction_type, SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 8. Average fund returns by category
SELECT d.category,
       ROUND(AVG(p.return_1yr_pct), 2) AS average_1yr_return
FROM fact_performance p
JOIN dim_fund d ON p.amfi_code = d.amfi_code
GROUP BY d.category;

-- 9. Number of schemes by fund house
SELECT fund_house, COUNT(*) AS total_schemes
FROM dim_fund
GROUP BY fund_house
ORDER BY total_schemes DESC;

-- 10. Top 5 funds by 3-year returns
SELECT d.scheme_name, p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund d ON p.amfi_code = d.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 5;

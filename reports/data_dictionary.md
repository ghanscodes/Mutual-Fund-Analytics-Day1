
# Mutual Fund Analytics – Data Dictionary

## 1. Fund Master (01_fund_master.csv)

| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Unique AMFI scheme identifier |
| fund_house | Text | Mutual fund company name |
| scheme_name | Text | Name of the mutual fund scheme |
| category | Text | Fund category |
| sub_category | Text | Detailed fund classification |
| plan | Text | Direct or Regular plan |
| launch_date | Date | Scheme launch date |
| benchmark | Text | Benchmark index |
| expense_ratio_pct | Float | Annual expense ratio |
| exit_load_pct | Float | Exit load percentage |
| min_sip_amount | Integer | Minimum SIP amount |
| min_lumpsum_amount | Integer | Minimum lump-sum investment |
| fund_manager | Text | Fund manager name |
| risk_category | Text | Risk classification |
| sebi_category_code | Text | SEBI category code |

## 2. NAV History (02_nav_history.csv)

| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Unique scheme identifier |
| date | Date | NAV record date |
| nav | Float | Net Asset Value |

## 3. AUM by Fund House (03_aum_by_fund_house.csv)

| Column | Data Type | Description |
|---|---|---|
| date | Date | Reporting date |
| fund_house | Text | Mutual fund company |
| aum_lakh_crore | Float | Assets under management in lakh crore |
| aum_crore | Float | Assets under management in crore |
| num_schemes | Integer | Number of schemes |

## 4. Monthly SIP Inflows (04_monthly_sip_inflows.csv)

| Column | Data Type | Description |
|---|---|---|
| month | Text | Reporting month |
| sip_inflow_crore | Float | Monthly SIP inflow |
| active_sip_accounts_crore | Float | Active SIP accounts |
| new_sip_accounts_lakh | Float | New SIP accounts |
| sip_aum_lakh_crore | Float | SIP assets under management |
| yoy_growth_pct | Float | Year-on-year SIP growth |

## 5. Category Inflows (05_category_inflows.csv)

Contains monthly investment inflows grouped by mutual fund category.

## 6. Industry Folio Count (06_industry_folio_count.csv)

Contains industry-level mutual fund folio information.

## 7. Scheme Performance (07_scheme_performance.csv)

| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Unique scheme identifier |
| return_1yr_pct | Float | One-year return |
| return_3yr_pct | Float | Three-year return |
| return_5yr_pct | Float | Five-year return |
| benchmark_3yr_pct | Float | Benchmark three-year return |
| alpha | Float | Excess risk-adjusted return |
| beta | Float | Market sensitivity |
| sharpe_ratio | Float | Risk-adjusted performance |
| sortino_ratio | Float | Downside risk-adjusted performance |
| std_dev_ann_pct | Float | Annualised standard deviation |
| max_drawdown_pct | Float | Maximum observed decline |
| aum_crore | Float | Assets under management |
| expense_ratio_pct | Float | Expense ratio |

## 8. Investor Transactions (08_investor_transactions.csv)

| Column | Data Type | Description |
|---|---|---|
| transaction_id | Text | Unique transaction identifier |
| investor_id | Text | Investor identifier |
| transaction_date | Date | Transaction date |
| amfi_code | Integer | Scheme identifier |
| transaction_type | Text | SIP, Lumpsum or Redemption |
| amount_inr | Float | Transaction amount in INR |
| state | Text | Investor state |
| city | Text | Investor city |
| city_tier | Text | City classification |
| age_group | Text | Investor age group |
| gender | Text | Investor gender |
| annual_income_lakh | Float | Annual income in lakh |
| payment_mode | Text | Payment method |
| kyc_status | Text | KYC verification status |

## 9. Portfolio Holdings (09_portfolio_holdings.csv)

Contains scheme-level portfolio holdings and their allocation details.

## 10. Benchmark Indices (10_benchmark_indices.csv)

Contains historical benchmark index observations and their dates and values.

## Data Sources

- Original CSV datasets supplied for the Mutual Fund Analytics project.
- Live NAV information retrieved from MFAPI.
- AMFI scheme codes used as scheme identifiers.

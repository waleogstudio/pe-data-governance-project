# Data Dictionary

Field-level definitions for all four source tables. Classification labels follow a Purview/Microsoft Information Protection-style scheme: `Public`, `Internal`, `Confidential`, `Highly Confidential` (PII/deal-sensitive).

## `portfolio_companies` — source: Portfolio Monitoring System

| Field | Type | Description | Classification | Owner |
|---|---|---|---|---|
| company_id | string (PK) | Unique identifier for a portfolio company | Internal | Deal Team |
| company_name | string | Legal/trading name of the company | Internal | Deal Team |
| sector | string | Industry sector (controlled list: Industrials, Healthcare, Fintech, Technology, Consumer) | Internal | Deal Team |
| hq_country | string | Headquarters country — should conform to ISO country naming standard | Internal | Data Governance |
| ownership_pct | numeric | Fund's equity ownership percentage (0–100) | Confidential | Deal Team |
| investment_date | date (YYYY-MM-DD) | Date of initial investment | Internal | Deal Team |
| status | string (enum) | `active` or `exited` | Internal | Deal Team |

## `deals` — source: Deal Tracking System

| Field | Type | Description | Classification | Owner |
|---|---|---|---|---|
| deal_id | string (PK) | Unique identifier for a deal | Internal | Deal Team |
| portfolio_company_id | string (FK → portfolio_companies.company_id) | Company the deal relates to | Internal | Deal Team |
| deal_name | string | Descriptive deal name | Internal | Deal Team |
| deal_stage | string (enum) | `pending`, `closed`, `exited` — no other values valid | Internal | Deal Team |
| deal_amount_usd | numeric | Total transaction value in USD | Highly Confidential | Deal Team |
| deal_date | date (YYYY-MM-DD) | Date deal reached its current stage | Internal | Deal Team |
| lead_partner | string | Deal team partner responsible | Confidential | Deal Team |
| sector | string | Should match portfolio_companies.sector for the same company | Internal | Deal Team |

## `investors` — source: Fund/LP Management System

| Field | Type | Description | Classification | Owner |
|---|---|---|---|---|
| investor_id | string (PK) | Unique identifier for an LP | Confidential | Fund Operations |
| investor_name | string | Legal name of the investor | Confidential | Fund Operations |
| investor_type | string (enum) | Pension Fund, Family Office, Sovereign Wealth Fund, Endowment | Internal | Fund Operations |
| commitment_amount_usd | numeric | Total capital committed to the fund | Highly Confidential | Fund Operations |
| fund_id | string (FK) | Fund the commitment belongs to | Internal | Fund Operations |

## `financials` — source: Portfolio Company Reporting (submitted by portfolio company finance teams)

| Field | Type | Description | Classification | Owner |
|---|---|---|---|---|
| company_id | string (FK → portfolio_companies.company_id) | Company the financials belong to | Internal | Portfolio Finance |
| fiscal_year | integer | Reporting fiscal year | Internal | Portfolio Finance |
| revenue_usd | numeric | Annual revenue, must be ≥ 0 | Highly Confidential | Portfolio Finance |
| ebitda_usd | numeric | Annual EBITDA | Highly Confidential | Portfolio Finance |
| currency | string (enum) | Reporting currency of the source filing (USD, EUR, GBP) before USD conversion | Internal | Portfolio Finance |

"""
Generates synthetic private-equity source data with deliberately planted
data quality issues, simulating the kind of messy multi-system data a
data governance/quality analyst would encounter in a PE firm:

  - portfolio_companies.csv : from a portfolio monitoring system
  - deals.csv               : from a deal tracking system
  - investors.csv           : from a fund/LP management system
  - financials.csv          : from portfolio company reporting

Planted issues (used later by data_quality/quality_rules.sql):
  - duplicate deal_id
  - duplicate company represented under two ids with inconsistent naming
  - inconsistent country naming ("USA" vs "United States" vs "U.S.")
  - missing required fields (lead_partner, ebitda)
  - invalid/out-of-range values (negative revenue, bad enum values)
  - orphaned foreign keys (deal referencing a company_id that doesn't exist)
"""

import pandas as pd

portfolio_companies = pd.DataFrame([
    {"company_id": "PC-001", "company_name": "Brightline Logistics", "sector": "Industrials", "hq_country": "United States", "ownership_pct": 62, "investment_date": "2019-03-14", "status": "active"},
    {"company_id": "PC-002", "company_name": "Meridian Health Group", "sector": "Healthcare", "hq_country": "USA", "ownership_pct": 45, "investment_date": "2020-07-01", "status": "active"},
    {"company_id": "PC-003", "company_name": "Northfield Payments", "sector": "Fintech", "hq_country": "United Kingdom", "ownership_pct": 71, "investment_date": "2018-11-20", "status": "exited"},
    {"company_id": "PC-004", "company_name": "Cascade Software Inc", "sector": "Technology", "hq_country": "U.S.", "ownership_pct": 33, "investment_date": "2021-02-09", "status": "active"},
    {"company_id": "PC-004B", "company_name": "Cascade Software", "sector": "Technology", "hq_country": "United States", "ownership_pct": 33, "investment_date": "2021-02-09", "status": "active"},  # duplicate of PC-004 under a different id/name
    {"company_id": "PC-005", "company_name": "Alden Materials Co", "sector": "Industrials", "hq_country": "Germany", "ownership_pct": None, "investment_date": "2017-05-30", "status": "active"},  # missing ownership_pct
    {"company_id": "PC-006", "company_name": "Solace Consumer Brands", "sector": "Consumer", "hq_country": "France", "ownership_pct": 55, "investment_date": "2022-01-18", "status": "active"},
])

deals = pd.DataFrame([
    {"deal_id": "D-1001", "portfolio_company_id": "PC-001", "deal_name": "Brightline Buyout", "deal_stage": "closed", "deal_amount_usd": 185_000_000, "deal_date": "2019-03-14", "lead_partner": "S. Novak", "sector": "Industrials"},
    {"deal_id": "D-1002", "portfolio_company_id": "PC-002", "deal_name": "Meridian Growth Investment", "deal_stage": "closed", "deal_amount_usd": 90_000_000, "deal_date": "2020-07-01", "lead_partner": None, "sector": "Healthcare"},  # missing lead_partner
    {"deal_id": "D-1003", "portfolio_company_id": "PC-003", "deal_name": "Northfield Recapitalization", "deal_stage": "exited", "deal_amount_usd": 210_000_000, "deal_date": "2018-11-20", "lead_partner": "R. Chen", "sector": "Fintech"},
    {"deal_id": "D-1004", "portfolio_company_id": "PC-004", "deal_name": "Cascade Growth Round", "deal_stage": "closed", "deal_amount_usd": 60_000_000, "deal_date": "2021-02-09", "lead_partner": "R. Chen", "sector": "Technology"},
    {"deal_id": "D-1004", "portfolio_company_id": "PC-004", "deal_name": "Cascade Growth Round", "deal_stage": "closed", "deal_amount_usd": 60_000_000, "deal_date": "2021-02-09", "lead_partner": "R. Chen", "sector": "Technology"},  # exact duplicate row/id
    {"deal_id": "D-1005", "portfolio_company_id": "PC-005", "deal_name": "Alden Carveout", "deal_stage": "pending", "deal_amount_usd": 40_000_000, "deal_date": "2017-05-30", "lead_partner": "S. Novak", "sector": "Industrials"},
    {"deal_id": "D-1006", "portfolio_company_id": "PC-006", "deal_name": "Solace Platform Acquisition", "deal_stage": "closd", "deal_amount_usd": 75_000_000, "deal_date": "2022-01-18", "lead_partner": "A. Osei", "sector": "Consumer"},  # invalid enum value "closd"
    {"deal_id": "D-1007", "portfolio_company_id": "PC-999", "deal_name": "Ghost Deal", "deal_stage": "closed", "deal_amount_usd": 15_000_000, "deal_date": "2023-06-01", "lead_partner": "A. Osei", "sector": "Unknown"},  # orphaned FK: PC-999 doesn't exist
])

investors = pd.DataFrame([
    {"investor_id": "INV-01", "investor_name": "Highland State Pension Fund", "investor_type": "Pension Fund", "commitment_amount_usd": 150_000_000, "fund_id": "FUND-VII"},
    {"investor_id": "INV-02", "investor_name": "Larkspur Family Office", "investor_type": "Family Office", "commitment_amount_usd": 25_000_000, "fund_id": "FUND-VII"},
    {"investor_id": "INV-03", "investor_name": "Union Sovereign Wealth", "investor_type": "Sovereign Wealth Fund", "commitment_amount_usd": 300_000_000, "fund_id": "FUND-VIII"},
    {"investor_id": "INV-04", "investor_name": "Coastal Endowment Trust", "investor_type": "Endowment", "commitment_amount_usd": None, "fund_id": "FUND-VIII"},  # missing commitment_amount
])

financials = pd.DataFrame([
    {"company_id": "PC-001", "fiscal_year": 2023, "revenue_usd": 320_000_000, "ebitda_usd": 48_000_000, "currency": "USD"},
    {"company_id": "PC-002", "fiscal_year": 2023, "revenue_usd": 210_000_000, "ebitda_usd": None, "currency": "USD"},  # missing ebitda
    {"company_id": "PC-003", "fiscal_year": 2023, "revenue_usd": -5_000_000, "ebitda_usd": 12_000_000, "currency": "GBP"},  # invalid: negative revenue
    {"company_id": "PC-004", "fiscal_year": 2023, "revenue_usd": 95_000_000, "ebitda_usd": 18_000_000, "currency": "USD"},
    {"company_id": "PC-005", "fiscal_year": 2023, "revenue_usd": 140_000_000, "ebitda_usd": 22_000_000, "currency": "EUR"},
    {"company_id": "PC-006", "fiscal_year": 2023, "revenue_usd": 88_000_000, "ebitda_usd": 9_000_000, "currency": "EUR"},
])

if __name__ == "__main__":
    portfolio_companies.to_csv("raw/portfolio_companies.csv", index=False)
    deals.to_csv("raw/deals.csv", index=False)
    investors.to_csv("raw/investors.csv", index=False)
    financials.to_csv("raw/financials.csv", index=False)
    print("Wrote raw/portfolio_companies.csv, deals.csv, investors.csv, financials.csv")

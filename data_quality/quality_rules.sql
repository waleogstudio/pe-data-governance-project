-- Data Quality Rules
-- Each query below implements one rule from a standard data quality dimension
-- (completeness, uniqueness, validity, consistency, referential integrity, accuracy).
-- Written against SQLite syntax; run via run_quality_checks.py.

-- ============================================================
-- RULE: completeness_lead_partner
-- Dimension: Completeness
-- Every closed/exited deal must have a lead partner on record.
-- ============================================================
SELECT deal_id, deal_name, deal_stage, lead_partner
FROM deals
WHERE lead_partner IS NULL OR TRIM(lead_partner) = '';

-- ============================================================
-- RULE: completeness_ebitda
-- Dimension: Completeness
-- Every financials row must report EBITDA.
-- ============================================================
SELECT company_id, fiscal_year, ebitda_usd
FROM financials
WHERE ebitda_usd IS NULL;

-- ============================================================
-- RULE: uniqueness_deal_id
-- Dimension: Uniqueness
-- deal_id is the primary key of deals and must be unique.
-- ============================================================
SELECT deal_id, COUNT(*) AS occurrences
FROM deals
GROUP BY deal_id
HAVING COUNT(*) > 1;

-- ============================================================
-- RULE: uniqueness_company_identity
-- Dimension: Uniqueness / Master Data
-- Same company should not exist under two different company_ids
-- (fuzzy match: same investment_date + same normalized name prefix).
-- ============================================================
SELECT a.company_id AS id_a, b.company_id AS id_b,
       a.company_name AS name_a, b.company_name AS name_b,
       a.investment_date
FROM portfolio_companies a
JOIN portfolio_companies b
  ON a.investment_date = b.investment_date
 AND a.company_id < b.company_id
 AND (
      REPLACE(REPLACE(LOWER(a.company_name), ' inc', ''), ' co', '') =
      REPLACE(REPLACE(LOWER(b.company_name), ' inc', ''), ' co', '')
 );

-- ============================================================
-- RULE: validity_deal_stage
-- Dimension: Validity
-- deal_stage must be one of the controlled glossary values.
-- ============================================================
SELECT deal_id, deal_stage
FROM deals
WHERE deal_stage NOT IN ('pending', 'closed', 'exited');

-- ============================================================
-- RULE: consistency_country_naming
-- Dimension: Consistency
-- hq_country should conform to a single standard, not free text variants.
-- ============================================================
SELECT company_id, company_name, hq_country
FROM portfolio_companies
WHERE hq_country IN ('USA', 'U.S.')  -- non-standard variants of "United States"
   OR hq_country NOT IN ('United States', 'United Kingdom', 'Germany', 'France');

-- ============================================================
-- RULE: referential_integrity_deal_company
-- Dimension: Referential Integrity
-- Every deal must reference a portfolio company that actually exists.
-- ============================================================
SELECT d.deal_id, d.portfolio_company_id
FROM deals d
LEFT JOIN portfolio_companies pc ON d.portfolio_company_id = pc.company_id
WHERE pc.company_id IS NULL;

-- ============================================================
-- RULE: accuracy_negative_revenue
-- Dimension: Accuracy
-- Revenue cannot be negative.
-- ============================================================
SELECT company_id, fiscal_year, revenue_usd
FROM financials
WHERE revenue_usd < 0;

-- ============================================================
-- RULE: completeness_commitment_amount
-- Dimension: Completeness
-- Every investor record must have a commitment amount.
-- ============================================================
SELECT investor_id, investor_name, commitment_amount_usd
FROM investors
WHERE commitment_amount_usd IS NULL;

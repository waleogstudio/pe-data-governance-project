# Metadata Catalog Entries

Sample catalog entries in the schema you'd actually configure in Collibra (Asset/Domain/Community model) or Alation (Data Source/Schema/Table with stewardship and certification). These are the entries a Data Governance Analyst would publish so the assets are discoverable and trustworthy.

---

**Asset:** `deals`
**Asset Type:** Physical Table
**Domain / Community:** Deal Management
**Business Owner:** Deal Team Partner
**Data Steward:** Data Governance Analyst
**Source System:** Deal Tracking System
**Classification:** Highly Confidential (contains `deal_amount_usd`)
**Certification Status:** ⚠️ Not Certified — open data quality issues (see quality_report.md: duplicate deal_id, invalid deal_stage value, orphaned FK)
**Refresh Cadence:** Daily, 6:00 AM ET
**Related Glossary Terms:** Deal, Deal Stage, Lead Partner
**Upstream Lineage:** Deal Tracking System
**Downstream Lineage:** Deal Reporting Dashboard, Quarterly Investor Report

---

**Asset:** `portfolio_companies`
**Asset Type:** Physical Table
**Domain / Community:** Portfolio Management
**Business Owner:** Deal Team Partner
**Data Steward:** Data Governance Analyst
**Source System:** Portfolio Monitoring System
**Classification:** Confidential (contains `ownership_pct`)
**Certification Status:** ⚠️ Not Certified — duplicate company record (PC-004 / PC-004B) and inconsistent country naming pending remediation
**Refresh Cadence:** Daily, 6:00 AM ET
**Related Glossary Terms:** Portfolio Company, Ownership Percentage, Exit
**Upstream Lineage:** Portfolio Monitoring System
**Downstream Lineage:** `deals` (referenced by FK), Portfolio Reporting Dashboard

---

**Asset:** `investors`
**Asset Type:** Physical Table
**Domain / Community:** Fund Operations
**Business Owner:** Head of Fund Operations
**Data Steward:** Data Governance Analyst
**Source System:** Fund / LP Management System
**Classification:** Highly Confidential (contains `commitment_amount_usd`, LP identity)
**Certification Status:** ⚠️ Not Certified — missing commitment amount for one LP record
**Refresh Cadence:** Weekly, Monday 7:00 AM ET
**Related Glossary Terms:** Limited Partner, Commitment Amount, Fund
**Upstream Lineage:** Fund / LP Management System
**Downstream Lineage:** Investor Relations Reporting

---

**Asset:** `financials`
**Asset Type:** Physical Table
**Domain / Community:** Portfolio Finance
**Business Owner:** Portfolio Company CFO (per company)
**Data Steward:** Data Governance Analyst
**Source System:** Portfolio Company Finance Reporting (manual submission, multiple currencies)
**Classification:** Highly Confidential (`revenue_usd`, `ebitda_usd`)
**Certification Status:** ⚠️ Not Certified — negative revenue value and missing EBITDA pending remediation
**Refresh Cadence:** Quarterly, aligned to portfolio company reporting calendar
**Related Glossary Terms:** EBITDA
**Upstream Lineage:** Portfolio Company Finance Reporting → FX conversion (undocumented — see data_lineage.md gap)
**Downstream Lineage:** Valuation Model, Quarterly Investor Report

---

**Certification workflow note:** In Collibra/Alation, an asset moves from `Draft` → `Under Review` → `Certified` only after its open data quality issues are remediated and a steward signs off. All four assets above are intentionally left `Not Certified` to demonstrate the review/remediation state a steward manages day to day — not because the demo is incomplete.

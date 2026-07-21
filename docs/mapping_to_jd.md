# Mapping This Project to the Jr. Data Lieutenant JD

Use this as your interview cheat sheet — each row is a JD line, what's in the repo that proves it, and a talking point that connects it to your **real** experience (CLA, Shell Energy, Bank of the West, AkzoNobel), not just the demo.

| JD line | Artifact in this repo | Talking point tying to your real background |
|---|---|---|
| "Support implementation and ongoing operation of data governance initiatives" | Whole repo structure | "At CLA I did this at enterprise scale with Purview/Alation across 15 domains — this project is the same operating model (glossary → dictionary → lineage → quality → catalog) applied to a PE-specific dataset." |
| "Execute day-to-day data governance activities, stewardship support, documentation, issue tracking" | `governance/stewardship_raci.md`, `data_quality/quality_report.md` | Describe your CLA Data Governance Committee facilitation and KPI dashboards — same escalation model, smaller scale here. |
| "Maintain data dictionaries, business glossaries, data lineage" | `governance/data_dictionary.md`, `business_glossary.md`, `data_lineage.md` | You've built these in Collibra at CLA and Shell Energy — walk through how the Collibra/Alation UI would represent the same artifacts you're showing on GitHub. |
| "Define and implement data quality rules and validations" | `data_quality/quality_rules.sql` | Direct parallel to your Databricks rule design at CLA/Shell Energy (35% and 99.9% integrity results) — here in plain SQL so it's tool-agnostic and inspectable. |
| "Monitor data quality dashboards and reports" | `data_quality/quality_report.md`, `quality_metrics.csv` | You've built these exact scorecards in Power BI — mention `quality_metrics.csv` is deliberately shaped to drop straight into a Power BI/Tableau scorecard. |
| "Investigate data quality issues and coordinate remediation with data owners/IT" | `metadata/catalog_entries.md` certification status notes | Explain the Draft → Under Review → Certified workflow you ran in Collibra, and how the RACI in this repo assigns who fixes what. |
| "Maintain metadata repositories and catalog entries" | `metadata/catalog_entries.md` | Parallel to your Alation Data Hub / Unified Catalog administration at CLA. |
| "Support master/reference data management, resolving duplicates" | `uniqueness_company_identity` rule catching PC-004/PC-004B | Direct callback to your CLA MDM consolidation work ("consolidated disparate customer records... improving client onboarding"). |
| "Familiarity with DAMA-DMBOK" | Referenced throughout; you hold CDMP | Lead with this — it's a certification, not just familiarity. Say it plainly. |
| "Experience in financial services or private equity" (nice-to-have) | Entire dataset domain (deals, LPs, portfolio companies) | Be honest: your direct experience is banking (Bank of the West) and energy (Shell Energy), not PE. This project is explicitly how you closed that gap — say so, don't overclaim PE experience you don't have. |
| "Cloud data platforms" (nice-to-have) | Not built here (kept the demo local/lightweight on purpose) | You have real Databricks/Azure/AWS/Snowflake/BigQuery experience — mention it verbally; no need to over-engineer the demo to prove tools you've already used in production for years. |

## The question you should prepare for yourself

Your resume shows 10+ years, a "Data Governance Lead" title, and CDMP certification — well above what a role titled "Jr." typically implies, even though the actual responsibilities in this JD (stewardship execution, glossary/lineage maintenance, quality rule design) are exactly your daily work at CLA and Shell Energy. Expect to be asked directly why you're interested in a role at this level. That answer has to come from you — but it's worth having a clean, one-sentence version ready (e.g., pivoting into private equity specifically, wanting deep hands-on IC work vs. people management, or firm/compensation/flexibility reasons) rather than being caught improvising on it in the room.

## How to actually use this in the interview
- Have the GitHub repo open or share your screen. Walk through `README.md` → `business_glossary.md` → `quality_rules.sql` → `quality_report.md` in that order — it mirrors how you'd actually onboard a new data domain.
- When they ask "tell me about a time you found and fixed a data quality issue," don't just cite CLA/Shell Energy from memory — point at the `uniqueness_company_identity` or `referential_integrity_deal_company` rule and narrate it as a live example, then bridge to the real, larger-scale version from your career.

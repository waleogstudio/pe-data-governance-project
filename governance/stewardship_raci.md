# Data Ownership & Stewardship RACI

Defines who is Responsible, Accountable, Consulted, and Informed for each data domain — the artifact a governance forum uses to resolve "who do I even ask about this field" disputes.

| Data Domain | Data Owner (Accountable) | Data Steward (Responsible) | Data Custodian (IT/Eng, Consulted) | Consumers (Informed) |
|---|---|---|---|---|
| Portfolio Companies | Deal Team Partner | Data Governance Analyst | Data Engineering | Portfolio Ops, Reporting, IR |
| Deals | Deal Team Partner | Data Governance Analyst | Data Engineering | Finance, Reporting, IR |
| Investors / LPs | Head of Fund Operations | Data Governance Analyst | Data Engineering | Investor Relations, Legal |
| Financials | Portfolio Company CFO (per company) | Data Governance Analyst | Data Engineering | Valuation Team, Reporting |

**Role definitions** (aligned to DAMA-DMBOK stewardship model):
- **Data Owner** — accountable for the business definition, appropriate use, and access decisions for a domain. Typically a business leader, not a technical role.
- **Data Steward** — responsible for day-to-day quality, documentation, glossary/catalog maintenance, and issue triage. This is the role this project is built around.
- **Data Custodian** — the technical team (Data Engineering/IT) that operates the systems and pipelines where data physically lives.
- **Consumers** — teams who use the data downstream and should be notified of quality issues or definition changes that affect them.

**Escalation path for data quality issues:** Steward identifies/investigates → logs issue with owner and affected consumers tagged → Custodian implements technical remediation if needed → Steward verifies fix → issue closed and logged in the governance issue tracker for trend reporting (see `data_quality/quality_report.md`).

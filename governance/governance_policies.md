# Governance Standards & Naming Conventions

## Naming conventions
- Table names: `lowercase_snake_case`, plural nouns (`portfolio_companies`, not `PortfolioCompany`)
- Primary keys: `<entity>_id` (e.g., `company_id`, `deal_id`)
- Foreign keys: match the referenced table's primary key name exactly (`portfolio_company_id` in `deals` refers to `company_id` in `portfolio_companies` — **note:** this is a real naming inconsistency this project intentionally left in place; see the JD-mapping doc for how it's used as a talking point on naming standard enforcement)
- Monetary fields: always suffixed with currency (`_usd`), never bare (`amount`)
- Enum/controlled-vocabulary fields: values documented in the business glossary; no free text for `deal_stage`, `status`, `investor_type`

## Classification policy (Purview/MIP-style labels)
| Label | Definition | Example fields |
|---|---|---|
| Public | No restriction | — |
| Internal | Employees only | `sector`, `deal_stage` |
| Confidential | Restricted to deal team / need-to-know | `ownership_pct`, `lead_partner`, `investor_id` |
| Highly Confidential | Deal-sensitive financial terms; restricted access + audit logging | `deal_amount_usd`, `commitment_amount_usd`, `revenue_usd`, `ebitda_usd` |

Classification labels should be inherited downstream through lineage (raw → curated → BI) so a field classified `Highly Confidential` at the source remains labeled that way in every derived asset — a common gap in governance programs that don't enforce label inheritance across lineage.

## Governance forum cadence
- **Data Governance Committee** — monthly; reviews new glossary terms, escalated quality issues, and policy exceptions
- **Data Steward working group** — biweekly; operational issue triage and remediation tracking
- Every meeting produces: attendee list, decisions made, open action items with owners and due dates (tracked in `docs/governance_forum_log_template.md`-style artifact — not included here to keep the repo focused, but worth mentioning as a real deliverable you'd produce)

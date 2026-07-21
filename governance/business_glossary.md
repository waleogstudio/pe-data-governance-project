# Business Glossary — PE Portfolio Data Domain

Modeled on a Collibra-style business glossary: each term has a definition, business owner, steward, and the physical assets it governs. In production this would live in Collibra/Alation as certified glossary terms with workflow-driven approval; here it's the same content as flat files.

| Term | Definition | Business Owner | Data Steward | Governed Assets |
|---|---|---|---|---|
| **Portfolio Company** | An operating company in which the fund holds an equity investment. | Deal Team / Investment Committee | Data Governance | `portfolio_companies` |
| **Deal** | A discrete investment transaction (buyout, growth investment, recapitalization, etc.) associated with one portfolio company. | Deal Team | Data Governance | `deals` |
| **Fund** | A pooled investment vehicle (e.g., Fund VII) raised from Limited Partners to make deals. | Fund Operations | Data Governance | `investors`, `deals` |
| **Limited Partner (LP) / Investor** | An external institution or entity (pension fund, sovereign wealth fund, endowment, family office) that commits capital to a fund. | Fund Operations / Investor Relations | Data Governance | `investors` |
| **Commitment Amount** | The total capital an LP has contractually agreed to provide to a fund, called down over time. | Fund Operations | Data Governance | `investors.commitment_amount_usd` |
| **Ownership Percentage** | The fund's equity stake in a portfolio company following a deal. | Deal Team | Data Governance | `portfolio_companies.ownership_pct` |
| **Deal Stage** | The lifecycle status of a deal: `pending`, `closed`, or `exited`. Must be one of these three controlled values. | Deal Team | Data Governance | `deals.deal_stage` |
| **EBITDA** | Earnings before interest, taxes, depreciation, and amortization — the standard profitability metric used to value portfolio companies. | Portfolio Finance | Data Governance | `financials.ebitda_usd` |
| **Exit** | The realization event where the fund disposes of its stake in a portfolio company (sale, IPO, etc.). | Deal Team | Data Governance | `portfolio_companies.status = 'exited'` |
| **Data Owner** | The business role accountable for the accuracy, definition, and appropriate use of a data domain. Owns "what should this data mean." | N/A (role definition) | N/A | — |
| **Data Steward** | The role responsible for day-to-day data quality, documentation, and issue resolution for a domain. Owns "is this data actually correct." | N/A (role definition) | N/A | — |

**Governance note:** Terms are versioned and require Data Governance Committee sign-off before status changes from `Draft` to `Certified` — mirrors the approval workflow used in Collibra/Alation glossary management.

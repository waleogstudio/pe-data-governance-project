# Data Lineage

End-to-end lineage from source systems through governed, quality-checked data products. In production this would be captured automatically (e.g., Purview Scanning/Atlas APIs, Alation's lineage harvester, or Databricks Unity Catalog lineage) rather than hand-documented — this diagram represents what those tools would surface.

```mermaid
flowchart LR
    subgraph Sources["Source Systems"]
        DTS["Deal Tracking System"]
        PMS["Portfolio Monitoring System"]
        FMS["Fund / LP Management System"]
        PCF["Portfolio Company Finance Reporting"]
    end

    subgraph Raw["Raw / Landing Layer"]
        R1["raw.deals"]
        R2["raw.portfolio_companies"]
        R3["raw.investors"]
        R4["raw.financials"]
    end

    subgraph DQ["Data Quality Layer"]
        Q["quality_rules.sql\ncompleteness, uniqueness,\nvalidity, referential integrity,\nconsistency, accuracy checks"]
    end

    subgraph Curated["Curated / Governed Layer"]
        C1["clean.deals"]
        C2["clean.portfolio_companies"]
        C3["clean.investors"]
        C4["clean.financials"]
    end

    subgraph Consume["Consumption"]
        DASH["Data Quality Scorecard"]
        BI["Reporting / BI Layer"]
        CAT["Metadata Catalog\n(Collibra / Alation / Purview equivalent)"]
    end

    DTS --> R1
    PMS --> R2
    FMS --> R3
    PCF --> R4

    R1 --> Q
    R2 --> Q
    R3 --> Q
    R4 --> Q

    Q --> C1 --> BI
    Q --> C2 --> BI
    Q --> C3 --> BI
    Q --> C4 --> BI

    Q --> DASH
    C1 & C2 & C3 & C4 --> CAT
```

**Known lineage gaps to remediate** (the kind of finding you'd log as a governance issue and track to closure):
- `deals.sector` is entered manually by the Deal Team and is not sourced from `portfolio_companies.sector` — creates a consistency risk if the two ever diverge for the same company.
- `financials.currency` reflects the portfolio company's local reporting currency; there is no documented FX-conversion lineage showing how `revenue_usd`/`ebitda_usd` were derived from local-currency source values. This should be traced back to the FX rate source and conversion date.

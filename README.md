# PE Portfolio Data Governance Starter Kit

A self-contained demonstration of a data governance & data quality operating model, applied to a synthetic private-equity dataset (deals, portfolio companies, LPs/investors, and portfolio company financials). Built as a portfolio project for a Data Governance role focused on stewardship, data quality, metadata management, and DAMA-DMBOK-aligned practices.

## Why this dataset

Most of my hands-on governance experience (Collibra, Alation, MS Purview, Ataccama, Databricks Unity Catalog, DAMA/DMBOK) comes from financial services and energy. This project applies the same operating model to a **private equity** data domain — deals, LP commitments, portfolio company financials — to show how it transfers to a new industry context, not just repeat what's already on my resume.

## What's in here

```
governance/
  business_glossary.md      Business terms, definitions, owners (Collibra-style)
  data_dictionary.md         Field-level definitions, classification, ownership
  data_lineage.md             Source-to-report lineage diagram + known gaps
  stewardship_raci.md         Data Owner / Steward / Custodian RACI by domain
  governance_policies.md      Naming conventions, classification labels, forum cadence
data_quality/
  quality_rules.sql           9 rules across 6 DQ dimensions (completeness, uniqueness,
                               validity, consistency, referential integrity, accuracy)
  run_quality_checks.py        Loads data, runs rules, generates the scorecard
  quality_report.md            Generated scorecard with failing records
  quality_metrics.csv          Rule-level metrics, shaped for a BI dashboard
metadata/
  catalog_entries.md           Sample catalog entries (Collibra/Alation/Purview-style)
data/
  generate_raw_data.py         Generates the synthetic source data (with planted issues)
  raw/                         The 4 source CSVs
docs/
  mapping_to_jd.md              How every artifact here maps to the job description
```

## How to run it

```bash
cd data && python3 generate_raw_data.py     # regenerate the raw source CSVs
cd ../data_quality && python3 run_quality_checks.py   # run all 9 quality rules
```

This regenerates `data/raw/*.csv` and `data_quality/quality_report.md` / `quality_metrics.csv` from scratch — nothing here is hand-faked; the report reflects what the rules actually find when run.

## The data quality issues, by design

The raw data has deliberately planted issues so the rules have something real to catch:
- A duplicate deal record (`D-1004` appears twice)
- A portfolio company duplicated under two IDs with slightly different names (`PC-004` / `PC-004B`) — a classic master data management problem
- Inconsistent country naming (`USA` / `U.S.` / `United States`)
- Missing required fields (a deal missing its lead partner, financials missing EBITDA, an LP missing its commitment amount)
- An invalid enum value (`deal_stage = "closd"`)
- An orphaned foreign key (a deal referencing a portfolio company that doesn't exist)
- A negative revenue value

All 9 rules currently fail against the raw data — that's expected, and it's the point: this is what a steward's first profiling pass looks like before remediation.

## Framework alignment

This project is organized around DAMA-DMBOK knowledge areas: **Data Governance** (policies, RACI), **Metadata Management** (catalog entries), **Data Quality** (rules and scorecard), and **Master Data Management** (duplicate company resolution). See `docs/mapping_to_jd.md` for how each piece maps directly to the job description this was built for.

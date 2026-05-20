# Healthcare Data Quality Monitoring & Governance Framework

**Author:** Gopikka V S | NIT Trichy 2024  
**Tech Stack:** Python, Pandas, NumPy, SQL, SQLite  
**Dataset:** Healthcare Analytics II — 318,438 patient records, 18 columns  

---

## Project Overview

This project implements an end-to-end Data Management and Governance framework on a real-world healthcare dataset. It covers the full data lifecycle — from raw data ingestion through quality checks, ETL standardisation, metadata cataloguing, policy compliance tracking, and SLA reporting.

Designed to mirror the data governance workflows used in enterprise healthcare and pharmaceutical organisations.

---

## Project Structure

```
healthcare-dq-governance/
│
├── data/
│   └── train_data.csv              # Raw healthcare dataset (318,438 rows)
│
├── scripts/
│   ├── 01_data_quality_checks.py   # Automated DQ checks — completeness, validity, duplicates, anomalies
│   ├── 02_etl_standardisation.py   # ETL pipeline — clean, standardise, enrich, load
│   └── 03_governance_metadata.py   # Metadata catalogue, policy tracker, lineage, SLA report
│
├── output/
│   ├── 00_dq_summary_report.csv    # Overall DQ score and grade
│   ├── 01_completeness_report.csv  # Column-level completeness analysis
│   ├── 02_validity_report.csv      # Categorical field validity checks
│   ├── 03_duplicate_report.csv     # Duplicate record detection
│   ├── 04_consistency_report.csv   # Business rule consistency checks
│   ├── 05_anomaly_report.csv       # IQR-based outlier detection
│   ├── 06_metadata_catalogue.csv   # Full column metadata with PII classification
│   ├── 07_policy_compliance_tracker.csv  # 5 governance policies with compliance status
│   ├── 08_data_lineage.csv         # 7-stage data lineage documentation
│   ├── 09_sla_compliance_report.csv # SLA metrics vs targets
│   ├── clean_healthcare_data.csv   # Standardised clean dataset
│   └── healthcare_governance.db   # SQLite DB with all tables
│
├── docs/
│   └── train_data_dictionary.csv   # Original data dictionary
│
└── README.md
```

---

## Key Results

| Check | Result |
|---|---|
| Dataset Size | 318,438 rows, 18 columns |
| Completeness Score | 99.92% |
| Validity Score | 100% |
| Duplicate Records | 0 |
| Consistency Issues | 0 |
| Missing Values Fixed | 4,645 → 0 |
| Overall DQ Score | 99.97% — Grade A |
| Policies Documented | 5 (HIPAA, GDPR, Retention, Completeness, Validity) |
| Data Lineage Stages | 7 stages documented |
| SLA Metrics | 6/6 targets met |

---

## How to Run

```bash
# 1. Install dependencies
pip install pandas numpy

# 2. Run data quality checks
cd scripts
python 01_data_quality_checks.py

# 3. Run ETL standardisation pipeline
python 02_etl_standardisation.py

# 4. Run governance metadata framework
python 03_governance_metadata.py
```

All outputs are saved to the `/output/` folder automatically.

---

## Governance Framework Highlights

**Data Quality Checks (Script 1)**
- Completeness check across all 18 columns with pass/warn/fail thresholds
- Validity check against approved domain values for categorical fields
- Duplicate detection at row, case, and patient levels
- Consistency checks for business rule violations
- IQR-based anomaly detection on numeric fields
- Weighted overall DQ score with letter grade

**ETL Standardisation (Script 2)**
- Column name standardisation to snake_case
- Missing value imputation using governance-approved strategy (median/mode)
- Categorical text normalisation
- Data enrichment with derived fields: severity_score, admission_priority, high_deposit_flag
- Audit log recorded to SQLite database for every pipeline run

**Governance Framework (Script 3)**
- Full metadata catalogue with data type, nullability, PII classification, and quality flag
- 5 policy compliance records covering HIPAA, GDPR, completeness, validity, and retention
- 7-stage data lineage from source system to reporting layer
- SLA compliance report comparing actual metrics to defined targets

---

## Skills Demonstrated

- Data quality management and governance framework design
- ETL pipeline development with audit logging
- Metadata management and data catalogue creation
- Policy documentation and compliance tracking
- Data lineage documentation
- SLA monitoring and reporting
- Healthcare data domain knowledge (HIPAA, PII classification)
- Python, Pandas, SQL, SQLite

---

*This project was built to demonstrate data management and governance capabilities applicable to enterprise healthcare and pharmaceutical data operations.*

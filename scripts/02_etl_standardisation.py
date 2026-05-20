"""
=============================================================
PROJECT: Healthcare Data Standardisation & ETL Pipeline
AUTHOR : Gopikka V S | NIT Trichy 2024
PURPOSE: Clean, standardise, enrich and load healthcare data
         following data governance best practices
=============================================================
"""

import pandas as pd
import numpy as np
import sqlite3
import os
from datetime import datetime

DATA_PATH   = "../data/train_data.csv"
OUTPUT_PATH = "../output/"
DB_PATH     = "../output/healthcare_governance.db"
os.makedirs(OUTPUT_PATH, exist_ok=True)

print("=" * 60)
print("  HEALTHCARE ETL STANDARDISATION PIPELINE")
print(f"  Run Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 60)

# ─── EXTRACT ──────────────────────────────────────────────────
print("\n[EXTRACT] Loading raw data...")
df_raw = pd.read_csv(DATA_PATH)
print(f"  Raw records loaded: {len(df_raw):,}")

# Save snapshot of raw data issues
raw_issues = {
    "total_records"  : len(df_raw),
    "missing_values" : df_raw.isnull().sum().sum(),
    "duplicate_rows" : df_raw.duplicated().sum(),
}
print(f"  Raw missing values : {raw_issues['missing_values']:,}")
print(f"  Raw duplicates     : {raw_issues['duplicate_rows']:,}")

# ─── TRANSFORM ────────────────────────────────────────────────
print("\n[TRANSFORM] Applying standardisation rules...")
df = df_raw.copy()

# 1. Standardise column names
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
print("  ✅ Column names standardised to snake_case")

# 2. Fill missing values with governance-approved defaults
df["bed_grade"]         = df["bed_grade"].fillna(df["bed_grade"].median())
df["city_code_patient"] = df["city_code_patient"].fillna(df["city_code_patient"].mode()[0])
print("  ✅ Missing values imputed using governance rules (median/mode)")

# 3. Standardise categorical text values
df["severity_of_illness"] = df["severity_of_illness"].str.strip().str.title()
df["type_of_admission"]   = df["type_of_admission"].str.strip().str.title()
df["department"]          = df["department"].str.strip().str.lower()
print("  ✅ Categorical text values standardised")

# 4. Remove duplicates
before = len(df)
df = df.drop_duplicates()
after  = len(df)
print(f"  ✅ Duplicates removed: {before - after:,} rows dropped")

# 5. Enrich — add derived columns
severity_map = {"Minor": 1, "Moderate": 2, "Extreme": 3}
df["severity_score"] = df["severity_of_illness"].map(severity_map).fillna(0).astype(int)

admission_map = {"Emergency": "High", "Trauma": "High", "Urgent": "Medium"}
df["admission_priority"] = df["type_of_admission"].map(admission_map).fillna("Standard")

df["high_deposit_flag"] = (df["admission_deposit"] > df["admission_deposit"].quantile(0.75)).astype(int)
df["data_processed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("  ✅ Derived columns added: severity_score, admission_priority, high_deposit_flag")

# 6. Validate after transform
post_missing = df.isnull().sum().sum()
print(f"  ✅ Post-transform missing values: {post_missing}")

# ─── LOAD ─────────────────────────────────────────────────────
print("\n[LOAD] Writing to structured outputs...")

# Save clean CSV
clean_csv = f"{OUTPUT_PATH}clean_healthcare_data.csv"
df.to_csv(clean_csv, index=False)
print(f"  ✅ Clean CSV saved: clean_healthcare_data.csv ({len(df):,} rows)")

# Save to SQLite database
conn = sqlite3.connect(DB_PATH)
df.to_sql("patient_data_clean", conn, if_exists="replace", index=False)

# Create governance audit table
audit_df = pd.DataFrame([{
    "pipeline_run_date"      : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "raw_record_count"       : raw_issues["total_records"],
    "clean_record_count"     : len(df),
    "records_dropped"        : raw_issues["total_records"] - len(df),
    "missing_before"         : raw_issues["missing_values"],
    "missing_after"          : post_missing,
    "columns_standardised"   : len(df.columns),
    "derived_columns_added"  : 3,
    "governance_approved_by" : "Gopikka V S",
}])
audit_df.to_sql("etl_audit_log", conn, if_exists="append", index=False)
conn.close()
print(f"  ✅ Data loaded to SQLite DB: healthcare_governance.db")
print(f"  ✅ ETL audit log recorded")

# ─── TRANSFORMATION SUMMARY ───────────────────────────────────
print("\n── TRANSFORMATION SUMMARY ─────────────────────────────")
print(f"  Records in   : {raw_issues['total_records']:,}")
print(f"  Records out  : {len(df):,}")
print(f"  Dropped      : {raw_issues['total_records'] - len(df):,}")
print(f"  Missing fixed: {raw_issues['missing_values']:,} → {post_missing}")
print(f"  New columns  : severity_score, admission_priority, high_deposit_flag")
print(f"  Output DB    : healthcare_governance.db")
print("\n" + "=" * 60)
print("  ETL PIPELINE COMPLETE")
print("=" * 60)

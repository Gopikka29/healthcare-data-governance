"""
=============================================================
PROJECT: Healthcare Data Quality Monitoring & Governance
AUTHOR : Gopikka V S | NIT Trichy 2024
PURPOSE: Automated data quality checks on hospital patient dataset
         covering completeness, validity, consistency, and anomaly detection
=============================================================
"""

import pandas as pd
import numpy as np
import json
from datetime import datetime
import os

# ─── CONFIG ──────────────────────────────────────────────────
DATA_PATH   = "../data/train_data.csv"
OUTPUT_PATH = "../output/"
os.makedirs(OUTPUT_PATH, exist_ok=True)

print("=" * 60)
print("  HEALTHCARE DATA QUALITY GOVERNANCE FRAMEWORK")
print(f"  Run Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 60)

# ─── LOAD DATA ────────────────────────────────────────────────
df = pd.read_csv(DATA_PATH)
print(f"\n✅ Dataset loaded: {df.shape[0]:,} rows | {df.shape[1]} columns\n")

# ─── 1. COMPLETENESS CHECK ────────────────────────────────────
print("── CHECK 1: COMPLETENESS ──────────────────────────────")

completeness = []
for col in df.columns:
    null_count   = df[col].isnull().sum()
    total        = len(df)
    complete_pct = round(((total - null_count) / total) * 100, 2)
    status       = "✅ PASS" if complete_pct == 100 else ("⚠️ WARN" if complete_pct >= 95 else "❌ FAIL")
    completeness.append({
        "Column"          : col,
        "Total_Records"   : total,
        "Null_Count"      : null_count,
        "Completeness_%"  : complete_pct,
        "Status"          : status
    })
    print(f"  {col:<40} {complete_pct:>6}%  {status}")

completeness_df = pd.DataFrame(completeness)
completeness_df.to_csv(f"{OUTPUT_PATH}01_completeness_report.csv", index=False)
print(f"\n  → Report saved: 01_completeness_report.csv")

# ─── 2. VALIDITY CHECK ────────────────────────────────────────
print("\n── CHECK 2: VALIDITY ──────────────────────────────────")

validity_rules = {
    "Severity of Illness"  : ["Minor", "Moderate", "Extreme"],
    "Type of Admission"    : ["Emergency", "Trauma", "Urgent"],
    "Ward_Type"            : ["P", "Q", "R", "S", "T", "U"],
    "Hospital_region_code" : ["X", "Y", "Z"],
}

validity_results = []
for col, valid_values in validity_rules.items():
    if col in df.columns:
        invalid_mask  = ~df[col].isin(valid_values) & df[col].notna()
        invalid_count = invalid_mask.sum()
        valid_pct     = round(((len(df) - invalid_count) / len(df)) * 100, 2)
        status        = "✅ PASS" if invalid_count == 0 else "❌ FAIL"
        print(f"  {col:<40} Valid: {valid_pct}%  Invalid rows: {invalid_count}  {status}")
        validity_results.append({
            "Column"        : col,
            "Valid_Values"  : str(valid_values),
            "Invalid_Count" : invalid_count,
            "Validity_%"    : valid_pct,
            "Status"        : status
        })

validity_df = pd.DataFrame(validity_results)
validity_df.to_csv(f"{OUTPUT_PATH}02_validity_report.csv", index=False)
print(f"\n  → Report saved: 02_validity_report.csv")

# ─── 3. DUPLICATE CHECK ───────────────────────────────────────
print("\n── CHECK 3: DUPLICATE RECORDS ─────────────────────────")

total_dupes      = df.duplicated().sum()
case_id_dupes    = df.duplicated(subset=["case_id"]).sum()
patient_dupes    = df.duplicated(subset=["patientid", "Type of Admission"]).sum()

print(f"  Full row duplicates        : {total_dupes:,}")
print(f"  Duplicate case_id records  : {case_id_dupes:,}")
print(f"  Patient duplicate admissions: {patient_dupes:,}")

dupe_status = "✅ PASS" if total_dupes == 0 else "❌ FAIL"
print(f"  Overall Status             : {dupe_status}")

dupe_report = pd.DataFrame([{
    "Full_Row_Duplicates"         : total_dupes,
    "Duplicate_Case_IDs"          : case_id_dupes,
    "Duplicate_Patient_Admissions": patient_dupes,
    "Status"                      : dupe_status
}])
dupe_report.to_csv(f"{OUTPUT_PATH}03_duplicate_report.csv", index=False)
print(f"\n  → Report saved: 03_duplicate_report.csv")

# ─── 4. CONSISTENCY CHECK ─────────────────────────────────────
print("\n── CHECK 4: CONSISTENCY ───────────────────────────────")

consistency_issues = []

# Admission deposit should be positive
neg_deposit = (df["Admission_Deposit"] < 0).sum()
print(f"  Negative Admission Deposits : {neg_deposit}")
consistency_issues.append({"Check": "Negative Admission Deposit", "Issue_Count": neg_deposit,
                            "Status": "✅ PASS" if neg_deposit == 0 else "❌ FAIL"})

# Visitors should be non-negative
neg_visitors = (df["Visitors with Patient"] < 0).sum()
print(f"  Negative Visitor Counts     : {neg_visitors}")
consistency_issues.append({"Check": "Negative Visitor Count", "Issue_Count": neg_visitors,
                            "Status": "✅ PASS" if neg_visitors == 0 else "❌ FAIL"})

# Extra rooms should be non-negative
neg_rooms = (df["Available Extra Rooms in Hospital"] < 0).sum()
print(f"  Negative Extra Rooms        : {neg_rooms}")
consistency_issues.append({"Check": "Negative Extra Rooms", "Issue_Count": neg_rooms,
                            "Status": "✅ PASS" if neg_rooms == 0 else "❌ FAIL"})

consistency_df = pd.DataFrame(consistency_issues)
consistency_df.to_csv(f"{OUTPUT_PATH}04_consistency_report.csv", index=False)
print(f"\n  → Report saved: 04_consistency_report.csv")

# ─── 5. ANOMALY DETECTION ─────────────────────────────────────
print("\n── CHECK 5: ANOMALY DETECTION ─────────────────────────")

numeric_cols = ["Admission_Deposit", "Visitors with Patient", "Available Extra Rooms in Hospital"]
anomaly_results = []

for col in numeric_cols:
    Q1     = df[col].quantile(0.25)
    Q3     = df[col].quantile(0.75)
    IQR    = Q3 - Q1
    lower  = Q1 - 1.5 * IQR
    upper  = Q3 + 1.5 * IQR
    outliers = ((df[col] < lower) | (df[col] > upper)).sum()
    pct    = round((outliers / len(df)) * 100, 2)
    status = "✅ PASS" if pct < 5 else "⚠️ WARN"
    print(f"  {col:<40} Outliers: {outliers:,} ({pct}%)  {status}")
    anomaly_results.append({
        "Column": col, "Lower_Bound": round(lower, 2),
        "Upper_Bound": round(upper, 2), "Outlier_Count": outliers,
        "Outlier_%": pct, "Status": status
    })

anomaly_df = pd.DataFrame(anomaly_results)
anomaly_df.to_csv(f"{OUTPUT_PATH}05_anomaly_report.csv", index=False)
print(f"\n  → Report saved: 05_anomaly_report.csv")

# ─── 6. OVERALL DATA QUALITY SCORE ───────────────────────────
print("\n── OVERALL DATA QUALITY SCORE ─────────────────────────")

avg_completeness = completeness_df["Completeness_%"].mean()
avg_validity     = validity_df["Validity_%"].mean() if not validity_df.empty else 100
no_dupes_score   = 100 if total_dupes == 0 else max(0, 100 - (total_dupes / len(df) * 100))
consistency_score= 100 if sum([r["Issue_Count"] for r in consistency_issues]) == 0 else 95
overall_score    = round((avg_completeness * 0.35 + avg_validity * 0.30 +
                          no_dupes_score * 0.20 + consistency_score * 0.15), 2)

grade = "A" if overall_score >= 90 else ("B" if overall_score >= 80 else ("C" if overall_score >= 70 else "D"))

summary = {
    "Run_Date"            : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "Total_Records"       : len(df),
    "Total_Columns"       : len(df.columns),
    "Completeness_Score"  : round(avg_completeness, 2),
    "Validity_Score"      : round(avg_validity, 2),
    "Duplicate_Free_Score": round(no_dupes_score, 2),
    "Consistency_Score"   : round(consistency_score, 2),
    "Overall_DQ_Score"    : overall_score,
    "Grade"               : grade
}

print(f"\n  Completeness Score  : {avg_completeness:.2f}%")
print(f"  Validity Score      : {avg_validity:.2f}%")
print(f"  Duplicate-Free Score: {no_dupes_score:.2f}%")
print(f"  Consistency Score   : {consistency_score:.2f}%")
print(f"\n  ★ OVERALL DATA QUALITY SCORE: {overall_score}% — Grade: {grade}")

summary_df = pd.DataFrame([summary])
summary_df.to_csv(f"{OUTPUT_PATH}00_dq_summary_report.csv", index=False)
with open(f"{OUTPUT_PATH}00_dq_summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(f"\n  → Summary saved: 00_dq_summary_report.csv")
print("\n" + "=" * 60)
print("  ALL CHECKS COMPLETE")
print("=" * 60)

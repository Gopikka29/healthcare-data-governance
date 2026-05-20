# Data Source

## Dataset: Healthcare Analytics II

**Source:** Kaggle  
**URL:** https://www.kaggle.com/datasets/nehaprabhavalkar/av-healthcare-analytics-ii  
**Size:** 318,438 rows | 18 columns  
**Format:** CSV  

## How to Use

1. Download `train_data.csv` from the Kaggle link above
2. Place it in this `/data/` folder
3. Run the scripts in order:
   ```
   python scripts/01_data_quality_checks.py
   python scripts/02_etl_standardisation.py
   python scripts/03_governance_metadata.py
   ```

## Sample Data

`sample_data.csv` in this folder contains the first 1,000 rows  
for quick testing without downloading the full dataset.

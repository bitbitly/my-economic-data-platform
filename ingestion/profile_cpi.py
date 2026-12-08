
from pathlib import Path
import pandas as pd

# Locate the raw CPI dataset
PROJECT_ROOT = Path(__file__).resolve().parents[1]
FILE_PATH = PROJECT_ROOT / "data" / "raw" / "cpi_2d.csv"

# Load the dataset
df = pd.read_csv(FILE_PATH)
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("========== CPI DATA PROFILING ==========")

# 1. Dataset dimensions
print("\n1. DATASET SIZE")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 2. Data types
print("\n2. DATA TYPES")
print(df.dtypes)

# 3. Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# 4. Duplicate records
print("\n4. DUPLICATE RECORDS")
print(f"Entire duplicate rows: {df.duplicated().sum()}")

print(
    "Duplicate date + division combinations:",
    df.duplicated(subset=["date", "division"]).sum()
)

# 5. Division categories
print("\n5. CPI DIVISIONS")
print(f"Number of divisions: {df['division'].nunique()}")
print(df["division"].value_counts())

# 6. Numerical summary
print("\n6. CPI INDEX SUMMARY")
print(df["index"].describe())

# 7. Date range
print("\n7. DATE RANGE")
print(f"Earliest: {df['date'].min()}")
print(f"Latest: {df['date'].max()}")

print("\n========== PROFILING COMPLETED ==========")

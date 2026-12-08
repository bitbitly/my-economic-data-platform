
from pathlib import Path
import pandas as pd

# Load raw CPI data
PROJECT_ROOT = Path(__file__).resolve().parents[1]
FILE_PATH = PROJECT_ROOT / "data" / "raw" / "cpi_2d.csv"

df = pd.read_csv(FILE_PATH)
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("========== MISSING VALUE INVESTIGATION ==========")

# 1. Missing values by division
print("\n1. MISSING VALUES BY DIVISION")

division_report = df.groupby("division").agg(
    total_records=("index", "size"),
    available_values=("index", "count"),
    missing_values=("index", lambda x: x.isna().sum()),
    first_available_date=(
        "date",
        lambda x: df.loc[x.index[df.loc[x.index, "index"].notna()], "date"].min()
    ),
    last_available_date=(
        "date",
        lambda x: df.loc[x.index[df.loc[x.index, "index"].notna()], "date"].max()
    )
)

print(division_report.to_string())

# 2. Missing values by year
print("\n2. MISSING VALUES BY YEAR")

df["year"] = df["date"].dt.year

missing_by_year = (
    df.groupby("year")["index"]
    .apply(lambda x: x.isna().sum())
)

print(missing_by_year[missing_by_year > 0].to_string())

# 3. Show examples of missing records
print("\n3. SAMPLE MISSING RECORDS")

missing_records = df[df["index"].isna()]

print(missing_records.head(15).to_string(index=False))

print("\n========== INVESTIGATION COMPLETED ==========")


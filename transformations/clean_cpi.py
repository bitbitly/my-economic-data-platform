
from pathlib import Path
import pandas as pd

# 1. Define file locations
PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "cpi_2d.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "cpi_clean.csv"

# 2. Load raw data
df = pd.read_csv(RAW_FILE, dtype={"division": "string"})

print("Starting CPI transformation...")

original_rows = len(df)
original_missing = df["index"].isna().sum()

# 3. Standardise date format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 4. Standardise division values
df["division"] = df["division"].str.strip()

# 5. Convert index to numeric
df["index"] = pd.to_numeric(df["index"], errors="coerce")

# 6. Validate required fields
if df["date"].isna().any():
    raise ValueError("Invalid or missing dates detected!")

if df["division"].isna().any():
    raise ValueError("Missing division values detected!")

# 7. Validate division categories
expected_divisions = {
    "overall",
    "01", "02", "03", "04", "05", "06", "07",
    "08", "09", "10", "11", "12", "13"
}

actual_divisions = set(df["division"].unique())
unexpected = actual_divisions - expected_divisions

if unexpected:
    raise ValueError(f"Unexpected divisions: {unexpected}")

# 8. Check monthly dates
if not df["date"].dt.day.eq(1).all():
    raise ValueError("Some dates are not the first day of the month!")

# 9. Check duplicate observations
if df.duplicated(subset=["date", "division"]).any():
    raise ValueError("Duplicate date and division combinations found!")

# 10. Save cleaned data
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

# 11. Print transformation summary
print("\n========== TRANSFORMATION SUMMARY ==========")
print(f"Original rows: {original_rows}")
print(f"Processed rows: {len(df)}")
print(f"Original missing index values: {original_missing}")
print(f"Processed missing index values: {df['index'].isna().sum()}")
print(f"Unique divisions: {df['division'].nunique()}")
print(f"Output file: {OUTPUT_FILE}")

print("\nCPI transformation completed successfully!")


from pathlib import Path

import pandas as pd
import requests

# 1. Define the official OpenDOSM dataset URL
URL = "https://storage.dosm.gov.my/cpi/cpi_2d.csv"

# 2. Find the main project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 3. Create the raw data folder if it doesn't exist
RAW_FOLDER = PROJECT_ROOT / "data" / "raw"
RAW_FOLDER.mkdir(parents=True, exist_ok=True)

# 4. Define where the downloaded file will be saved
FILE_PATH = RAW_FOLDER / "cpi_2d.csv"

# 5. Download the dataset
print("Downloading CPI dataset...")

response = requests.get(URL, timeout=30)
response.raise_for_status()

# 6. Save the original CSV file
FILE_PATH.write_bytes(response.content)

print(f"Dataset saved to: {FILE_PATH}")

# 7. Read the downloaded CSV using pandas
df = pd.read_csv(FILE_PATH)

# 8. Convert the date column into a proper date format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# 9. Display basic information
print("\nDataset successfully loaded!")
print(f"Total rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nFirst 5 records:")
print(df.head())

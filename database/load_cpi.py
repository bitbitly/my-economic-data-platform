
from pathlib import Path
import pandas as pd
import psycopg2

# 1. Locate the Silver CSV
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = PROJECT_ROOT / "data" / "processed" / "cpi_clean.csv"

# 2. Load CSV using Pandas
df = pd.read_csv(CSV_FILE)

# 3. Connect to PostgreSQL
connection = psycopg2.connect(
    host="localhost",
    port="5432",
    database="my_economic_data",
    user="postgres",
    password=input("Enter PostgreSQL password: ")
)

cursor = connection.cursor()

try:
    # 4. Prepare SQL insert statement
    insert_query = """
        INSERT INTO cpi_data (date, division, index)
        VALUES (%s, %s, %s)
    """

    # 5. Convert Pandas missing values to Python None
    records = [
        (
            row.date,
            row.division,
            None if pd.isna(row["index"]) else row["index"]
        )
        for _, row in df.iterrows()
    ]

    # 6. Insert records into PostgreSQL
    cursor.executemany(insert_query, records)

    # 7. Commit transaction
    connection.commit()

    print(f"Successfully loaded {len(records)} records!")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()

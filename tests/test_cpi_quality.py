
from pathlib import Path
import unittest
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "cpi_2d.csv"
SILVER_FILE = PROJECT_ROOT / "data" / "processed" / "cpi_clean.csv"


class TestCPIDataQuality(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.raw = pd.read_csv(RAW_FILE)
        cls.silver = pd.read_csv(SILVER_FILE)

        cls.silver["date"] = pd.to_datetime(cls.silver["date"])

    def test_row_count_preserved(self):
        self.assertEqual(len(self.raw), len(self.silver))

    def test_expected_columns(self):
        expected = ["date", "division", "index"]
        self.assertEqual(list(self.silver.columns), expected)

    def test_missing_values_preserved(self):
        self.assertEqual(
            self.raw["index"].isna().sum(),
            self.silver["index"].isna().sum()
        )

    def test_expected_missing_value_count(self):
        self.assertEqual(self.silver["index"].isna().sum(), 1464)

    def test_no_missing_dates(self):
        self.assertFalse(self.silver["date"].isna().any())

    def test_no_missing_divisions(self):
        self.assertFalse(self.silver["division"].isna().any())

    def test_no_duplicate_observations(self):
        self.assertFalse(
            self.silver.duplicated(
                subset=["date", "division"]
            ).any()
        )

    def test_expected_divisions(self):
        expected = {
            "overall",
            "01", "02", "03", "04", "05", "06", "07",
            "08", "09", "10", "11", "12", "13"
        }

        actual = set(self.silver["division"].unique())
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()

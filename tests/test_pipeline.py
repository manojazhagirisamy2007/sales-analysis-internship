import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from analyze_sales import prepare_data, run_analysis


class SalesPipelineTest(unittest.TestCase):
    def setUp(self):
        # Invented fixture only; it is not copied from the real Kaggle dataset.
        self.fixture = pd.DataFrame({
            "Order Date": [
                "2024-01-05", "2024-01-12", "2024-02-02",
                "2024-02-15", "2024-01-20", "not-a-date"
            ],
            "Category": ["Furniture", "Technology", "Furniture",
                         "Technology", "Office Supplies", "Furniture"],
            "Sales": [100, 200, 150, 250, 50, 999]
        })

    def test_cleaning_aggregation_and_outputs(self):
        cleaned, counts = prepare_data(self.fixture)
        self.assertEqual(counts["input_rows"], 6)
        self.assertEqual(counts["included_rows"], 5)
        self.assertEqual(counts["excluded_rows"], 1)
        self.assertEqual(cleaned.loc[cleaned["Month"] == "2024-01", "Sales"].sum(), 350)

        with tempfile.TemporaryDirectory() as tmp:
            summary = run_analysis(self.fixture, tmp)
            self.assertEqual(summary["included_rows"], 5)
            self.assertTrue((Path(tmp) / "monthly_sales.csv").exists())
            self.assertTrue((Path(tmp) / "category_sales.csv").exists())
            self.assertTrue((Path(tmp) / "monthly_category_sales.csv").exists())
            self.assertTrue((Path(tmp) / "summary.json").exists())
            self.assertTrue((Path(tmp) / "monthly_sales_by_category.png").exists())


if __name__ == "__main__":
    unittest.main()

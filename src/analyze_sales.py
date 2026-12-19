import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import friedmanchisquare



REQUIRED_COLUMNS = ["order_date", "category", "sales"]


def prepare_data(df):
    """Clean required fields and create a YYYY-MM month variable."""

    work = df.copy()

    # Normalize column names
    work.columns = (
        work.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )

    missing_columns = [c for c in REQUIRED_COLUMNS if c not in work.columns]
    if missing_columns:
        raise ValueError("Missing required columns: " + ", ".join(missing_columns))

    original_rows = len(work)

    work["order_date"] = pd.to_datetime(work["order_date"], errors="coerce")
    work["sales"] = pd.to_numeric(work["sales"], errors="coerce")

    valid = (
        work["order_date"].notna()
        & work["category"].notna()
        & work["sales"].notna()
    )

    cleaned = work.loc[valid].copy()
    cleaned["category"] = cleaned["category"].astype(str).str.strip()
    cleaned = cleaned.loc[cleaned["category"] != ""].copy()

    cleaned["Month"] = cleaned["order_date"].dt.to_period("M").astype(str)

    counts = {
        "input_rows": int(original_rows),
        "included_rows": int(len(cleaned)),
        "excluded_rows": int(original_rows - len(cleaned)),
    }

    # Keep the original analysis column names for the remaining code
    cleaned = cleaned.rename(columns={
        "order_date": "Order Date",
        "category": "Category",
        "sales": "Sales"
    })

    return cleaned, counts



def run_analysis(df, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    clean, counts = prepare_data(df)
    if clean.empty:
        raise ValueError("No valid records remain after applying the preregistered rules.")

    monthly_category = (
        clean.groupby(["Month", "Category"], as_index=False)["Sales"]
        .sum()
        .sort_values(["Month", "Category"])
    )
    monthly = (
        clean.groupby("Month", as_index=False)["Sales"]
        .sum()
        .sort_values("Month")
    )
    category = (
        monthly_category.groupby("Category")["Sales"]
        .agg(total_sales="sum", mean_monthly_sales="mean", median_monthly_sales="median")
        .reset_index()
        .sort_values("total_sales", ascending=False)
    )

    pivot = monthly_category.pivot(index="Month", columns="Category", values="Sales")
    complete = pivot.dropna(axis=0, how="any")
    test_result = {
        "test": "Friedman test",
        "complete_months": int(len(complete)),
        "categories": int(len(complete.columns)),
        "alpha": 0.05,
        "statistic": None,
        "p_value": None,
        "kendalls_w": None,
        "status": "not_run",
        "note": "",
    }

    if len(complete.columns) >= 2 and len(complete) >= 2:
        arrays = [complete[col].to_numpy() for col in complete.columns]
        try:
            stat, p_value = friedmanchisquare(*arrays)
            w = float(stat / (len(complete) * (len(complete.columns) - 1)))
            test_result.update({
                "statistic": float(stat),
                "p_value": float(p_value),
                "kendalls_w": w,
                "status": "completed",
                "note": "Interpret as an association/difference, not causation.",
            })
        except ValueError as exc:
            test_result["note"] = f"Test could not be computed: {exc}"
    else:
        test_result["note"] = "Need at least 2 categories and 2 complete months."

    summary = {
        **counts,
        "valid_months": int(clean["Month"].nunique()),
        "categories_found": sorted(clean["Category"].unique().tolist()),
        "negative_sales_rows_retained": int((clean["Sales"] < 0).sum()),
        "zero_sales_rows_retained": int((clean["Sales"] == 0).sum()),
        "statistical_test": test_result,
        "mean_monthly_sales_ranking": category.sort_values(
            "mean_monthly_sales", ascending=False
        )["Category"].tolist(),
        "median_monthly_sales_ranking": category.sort_values(
            "median_monthly_sales", ascending=False
        )["Category"].tolist(),
    }

    monthly.to_csv(output_dir / "monthly_sales.csv", index=False)
    category.to_csv(output_dir / "category_sales.csv", index=False)
    monthly_category.to_csv(output_dir / "monthly_category_sales.csv", index=False)
    with open(output_dir / "summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    chart_data = monthly_category.pivot(index="Month", columns="Category", values="Sales").fillna(0)
    ax = chart_data.plot(figsize=(10, 5), marker="o")
    ax.set_title("Monthly Sales by Product Category")
    ax.set_xlabel("Month")
    ax.set_ylabel("Sales (source currency)")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "monthly_sales_by_category.png", dpi=150)
    plt.close()

    return summary


def main():
    parser = argparse.ArgumentParser(description="Run preregistered Superstore sales analysis.")
    parser.add_argument("--input", required=True, help="Path to SuperStoreOrders.csv")
    parser.add_argument("--output", default="outputs", help="Output directory")
    args = parser.parse_args()

    data = pd.read_csv(args.input)
    summary = run_analysis(data, args.output)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

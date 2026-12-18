# Analysis Preregistration

## 1. Study title
Monthly Sales Patterns Across Product Categories in the Superstore Sales Dataset

## 2. Research question
How do monthly sales vary across different product categories in the Superstore Sales dataset?

## 3. Rationale
Sales can change over time and may differ among product categories. Summarising sales by month and category can describe these patterns and help identify areas for further investigation.

## 4. Population and study units
- Target population: sales order-line records contained in the selected Kaggle Superstore Sales dataset.
- Study period: the full observation window available in the downloaded dataset, after valid order dates are identified.
- Unit of raw observation: one row in the CSV.
- Unit for the primary comparison: one calendar month, with sales summed separately for each product category.

## 5. Exposure / grouping variable and comparator
- Grouping variable: `Category` (the product category recorded in the dataset).
- Time variable: `Order Date`, converted to calendar month (`YYYY-MM`).
- Comparator: monthly sales totals across the categories represented in the valid data.

## 6. Outcomes and measures
- Primary outcome: total `Sales` per calendar month and product category.
- Secondary descriptive measures: total sales by category across the full dataset; mean and median monthly sales for each category.
- Currency: use the unit/currency represented in the source dataset. Do not convert currencies unless the source provides a documented conversion basis.

## 7. Hypotheses
- H0: The distribution of monthly sales totals is the same across the product categories being compared.
- H1: At least one product category has a different distribution of monthly sales totals.

## 8. Inclusion and exclusion rules
Include records with:
- a parseable `Order Date`;
- a non-missing `Category`;
- a numeric, non-missing `Sales` value.

Exclude records with:
- missing or invalid order dates;
- missing category;
- missing or non-numeric sales.

Do not remove zero or negative sales automatically. They may represent returns or adjustments; retain them and mention this limitation. Do not remove outliers solely because they are unusually large.

## 9. Data transformations
1. Read the CSV without changing the original file.
2. Parse `Order Date` as a date; invalid dates become missing and are excluded under the rules above.
3. Convert `Sales` to numeric; non-numeric values become missing and are excluded.
4. Remove rows failing the inclusion rules.
5. Create a month field from `Order Date` in `YYYY-MM` format.
6. Sum sales by month and category.
7. Calculate category-level total, mean monthly sales, and median monthly sales.
8. Save all tables and a chart to the `outputs/` directory.

## 10. Statistical analysis
Primary inferential test: Friedman test on month-matched sales totals, using only months with a non-missing value for every category included in the comparison. This treats each month as a matched block and compares category sales distributions across the same months.

Report:
- test statistic;
- p-value;
- number of complete months;
- number of categories;
- Kendall's W as an effect-size estimate: W = statistic / (n_months * (n_categories - 1)).

Use a significance threshold of 0.05. A p-value below 0.05 will be described as evidence of a difference in the observed monthly sales distributions, not proof of causation. If there are fewer than 2 categories or fewer than 2 complete months, report that the test could not be run. No post-hoc pairwise tests are preregistered.

## 11. Robustness / sensitivity checks
Compare the category ranking based on mean monthly sales with the ranking based on median monthly sales. If rankings differ, report that the mean may be influenced by unusually high or low months. The main inclusion rules remain unchanged.

## 12. Missing data and limitations
No imputation is planned. Missing required fields are excluded and their counts are recorded. Findings apply only to the dataset and its observation period. Monthly aggregates may hide transaction-level variation. Category sales totals may be affected by returns, discounts, price changes, and incomplete coverage. This observational analysis cannot establish causation.

## 13. Reproducible environment and files
- Python: 3.11 recommended.
- Package versions: see `requirements.txt`.
- Pipeline: `src/analyze_sales.py`.
- Synthetic pipeline test: `tests/test_pipeline.py`.
- Raw data location: `data/raw/SuperStoreOrders.csv`.
- Generated outputs: `outputs/`.

## 14. Data-blind pipeline check
Before analysing the real CSV, run the unit test using the small invented fixture in `tests/test_pipeline.py`. The expected monthly/category totals are asserted in the test. This validates the pipeline structure without inspecting real outcome patterns.

## 15. Preregistration timing
Complete this document and commit it to the repository before examining category/month outcome patterns. Record the commit date or timestamp in the internship submission notes.

# Sales Analysis: Reproducible Research Project

## Research question
How do monthly sales vary across different product categories in the Superstore Sales dataset?

This is an observational, descriptive study. It identifies patterns and associations; it does not claim that category or month causes sales changes.

## Dataset
- Source: Kaggle
- Dataset: Superstore Sales Dataset (uploaded by Rohit Sahoo)
- Expected CSV filename: `SuperStoreOrders.csv`
- Place the downloaded CSV in `data/raw/SuperStoreOrders.csv`.
- The analysis requires columns named `Order Date`, `Category`, and `Sales`.

Do not upload private or personally identifying customer data to a public repository. The analysis does not need customer names or IDs.

## Project structure
```text
sales_analysis_preregistration/
├── data/raw/                 # Put the Kaggle CSV here (not committed)
├── outputs/                  # Generated tables, summary and chart
├── src/analyze_sales.py      # Reproducible analysis pipeline
├── tests/test_pipeline.py    # Synthetic-data pipeline test
├── preregistration.md        # Analysis plan written before outcome inspection
├── requirements.txt          # Pinned Python packages
├── environment-lock.txt      # Environment record
└── README.md
```

## Setup (Python 3.11 recommended)
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the synthetic test first
```bash
python -m unittest discover -s tests -v
```
Expected: `OK` (one test passes).

## Run the analysis
1. Download the Kaggle dataset.
2. Put `SuperStoreOrders.csv` inside `data/raw/`.
3. Run:
```bash
python src/analyze_sales.py --input data/raw/SuperStoreOrders.csv --output outputs
```

Generated outputs:
- `monthly_sales.csv`
- `category_sales.csv`
- `monthly_category_sales.csv`
- `summary.json`
- `monthly_sales_by_category.png`

## Reproducibility
Use the pinned package versions in `requirements.txt`. Keep the original downloaded CSV unchanged. Record the Kaggle dataset URL and download date in your final report. The synthetic test uses invented records and does not inspect the real dataset.

## Submission
Push this folder to a GitHub repository. Set repository visibility to Public only if your internship instructions require a public link and the dataset/license permits it. Submit the GitHub repository URL in the internship portal.

# Sales Analysis Using Python

## Project Overview
This project analyzes sales data using Python to identify sales trends, compare product categories, and perform statistical analysis.

## Objectives
- Analyze sales performance by category.
- Identify top-performing product categories.
- Study monthly sales trends.
- Compare category-wise sales distributions.
- Perform statistical testing using the Friedman test.

## Technologies Used
- Python
- Pandas
- Matplotlib
- SciPy
- Git and GitHub

## Dataset Summary
- Total Input Rows: 51,290
- Included Rows: 19,072
- Excluded Rows: 32,218
- Valid Months: 48

### Categories
1. Furniture
2. Office Supplies
3. Technology

## Sales Results

| Category | Total Sales |
|---|---:|
| Office Supplies | 1,076,802 |
| Technology | 1,064,704 |
| Furniture | 933,505 |

## Statistical Analysis
- Test: Friedman Test
- Statistic: 15.125
- P-value: 0.0005196
- Kendall's W: 0.1576
- Significance Level: 0.05

The results indicate a statistically significant difference in monthly sales distributions among the three categories. This does not establish causation.

## Visualizations
The project generates:
- Monthly Sales by Category
- Category-wise Sales Bar Chart
- Category-wise Sales Pie Chart

## Project Structure

```text
sales_analysis_preregistration/
│
├── data/
│   └── raw/
│
├── outputs/
│   ├── category_sales.csv
│   ├── monthly_category_sales.csv
│   ├── monthly_sales.csv
│   ├── monthly_sales_by_category.png
│   ├── category_sales_bar.png
│   ├── category_sales_pie.png
│   └── summary.json
│
├── src/
│   ├── analyze_sales.py
│   └── create_charts.py
│
├── tests/
├── Sales_Analysis_Report.md
└── README.md
```

## How to Run

Install the required packages:

```bash
pip install pandas matplotlib scipy
```

Run the analysis:

```bash
py src/analyze_sales.py --input data/raw/SuperStoreOrders.csv
```

Generate charts:

```bash
py src/create_charts.py
```

## Conclusion
This project demonstrates data cleaning, exploratory sales analysis, statistical testing, and data visualization using Python.

## Author
Manojazhagirisamy

## Project Status
Completed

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

# SALES ANALYSIS – FINAL INTERNSHIP REPORT

## 1. Introduction

Sales Analysis is the process of examining sales data to understand business performance, identify trends, and compare product category performance.

This project analyzes the Superstore Sales Dataset using Python and statistical methods.

## 2. Research Objective

The main objective is to analyze and compare monthly sales performance across three product categories:

- Furniture
- Office Supplies
- Technology

## 3. Dataset Description

- Dataset Name: Superstore Sales Dataset
- Original Records: 51,290
- Included Records: 19,072
- Excluded Records: 32,218
- Valid Months: 48
- Number of Categories: 3

## 4. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- SciPy
- Statsmodels
- Jupyter Notebook
- GitHub

## 5. Data Cleaning and Preprocessing

The dataset was cleaned and processed using Python.

The following activities were performed:

- Loaded the CSV dataset.
- Checked column names and missing values.
- Converted order dates into monthly periods.
- Filtered the required records.
- Grouped sales by month and category.
- Generated monthly sales summary files.

No missing values were found in the final monthly category dataset.

## 6. Exploratory Data Analysis

The analysis covered three product categories:

1. Furniture
2. Office Supplies
3. Technology

The monthly sales data was used to compare category performance over 48 months.

## 7. Normality Testing

Shapiro-Wilk and Kolmogorov-Smirnov tests were performed.

Shapiro-Wilk results:

- Furniture: p = 0.16005
- Office Supplies: p = 0.04636
- Technology: p = 0.00088

The results indicate that normality was not rejected for Furniture, while it was rejected for Office Supplies and Technology at the 5% significance level.

## 8. Hypothesis Testing

The following statistical tests were performed:

| Statistical Test | P-value | Result |
|---|---:|---|
| Welch t-test | 0.04436 | Significant |
| Mann-Whitney U | 0.07438 | Not Significant |
| Paired t-test | 0.00047 | Significant |
| Wilcoxon Signed-Rank | 0.00059 | Significant |

Significance level: 0.05.

The paired tests indicated a statistically significant difference between the compared monthly sales series.

## 9. One-Way ANOVA

- F-statistic: 3.20659
- P-value: 0.04346

The result was statistically significant at the 5% level.

This analysis is treated as exploratory because monthly observations across categories are related.

## 10. Tukey HSD Test

Pairwise comparison results:

- Furniture vs Office Supplies: p = 0.0615
- Furniture vs Technology: p = 0.0955
- Office Supplies vs Technology: p = 0.9797

No pairwise comparison was statistically significant after Tukey adjustment.

## 11. Friedman Test

The Friedman test was used to compare the three related monthly sales categories.

- Friedman Statistic: 15.125
- P-value: 0.0005196
- Kendall's W: 0.15755
- Complete Months: 48
- Categories: 3

The result indicates a statistically significant difference in monthly sales distributions among the three categories.

## 12. 95% Confidence Intervals

| Category | Mean Monthly Sales | Lower 95% CI | Upper 95% CI |
|---|---:|---:|---:|
| Furniture | 19448.02 | 17706.48 | 21189.56 |
| Office Supplies | 22433.38 | 20671.41 | 24195.34 |
| Technology | 22181.33 | 20121.85 | 24240.82 |

Office Supplies recorded the highest average monthly sales.

## 13. Key Findings

- Office Supplies had the highest mean monthly sales.
- Technology ranked second.
- Furniture ranked third.
- Friedman testing identified statistically significant differences among the three related monthly sales categories.
- Tukey HSD did not identify significant pairwise differences.

## 14. Conclusion

This project successfully analyzed the Superstore Sales Dataset using Python.

The analysis compared monthly sales across Furniture, Office Supplies, and Technology categories using statistical methods.

Office Supplies recorded the highest average monthly sales, followed by Technology and Furniture.

The project provided practical experience in data cleaning, exploratory data analysis, statistical hypothesis testing, data visualization, and Python programming.

## 15. Future Improvements

- Analyze sales trends using additional datasets.
- Develop interactive sales dashboards.
- Apply time-series forecasting techniques.
- Explore regional and customer-level sales patterns.

## 16. Project Repository

GitHub Repository:

https://github.com/manojazhagirisamy2007/sales-analysis-internship

---

**Project Title:** Sales Analysis  
**Programming Language:** Python  
**Project Type:** Data Analysis Internship Project
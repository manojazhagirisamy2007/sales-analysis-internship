# Sales Analysis Using Python

## 1. Project Introduction

This project analyzes sales data using Python to understand sales performance across different product categories.

## 2. Research Objectives

- Analyze total sales across different categories.
- Identify the highest-performing category.
- Study monthly sales trends.
- Compare Furniture, Office Supplies, and Technology.
- Identify statistical differences in monthly sales distributions.

## 3. Technologies Used

- Python
- Pandas
- Matplotlib
- SciPy
- CSV Dataset
- VS Code

## 4. Dataset Description

| Description | Value |
|---|---:|
| Total Input Rows | 51,290 |
| Included Rows | 19,072 |
| Excluded Rows | 32,218 |
| Valid Months | 48 |
| Categories | 3 |

### Categories

1. Furniture
2. Office Supplies
3. Technology

## 5. Data Cleaning

The dataset was processed using Python.

- Data cleaning and filtering were performed.
- Monthly sales data was prepared.
- Category-wise sales were calculated.
- Negative sales rows retained: 0
- Zero sales rows retained: 0

## 6. Sales Analysis Results

| Category | Total Sales |
|---|---:|
| Office Supplies | 1,076,802 |
| Technology | 1,064,704 |
| Furniture | 933,505 |

### Sales Ranking

1. Office Supplies
2. Technology
3. Furniture

Office Supplies recorded the highest total sales among the three categories.

## 7. Statistical Analysis

**Test Used:** Friedman Test

| Measurement | Result |
|---|---:|
| Friedman Statistic | 15.125 |
| P-value | 0.0005196 |
| Significance Level | 0.05 |
| Kendall's W | 0.1576 |
| Complete Months | 48 |

### Interpretation

The p-value is less than 0.05.

Therefore, there is a statistically significant difference in monthly sales distributions among the three categories.

This result indicates a difference, not a cause-and-effect relationship.

## 8. Data Visualization

The following charts were generated using Matplotlib:

1. Monthly Sales by Category
2. Category-wise Total Sales Bar Chart
3. Category-wise Sales Percentage Pie Chart

### Output Files

- `monthly_sales_by_category.png`
- `category_sales_bar.png`
- `category_sales_pie.png`

## 9. Conclusion

The Sales Analysis project successfully analyzed the sales dataset using Python.

Office Supplies ranked first in total sales, followed by Technology and Furniture.

The Friedman statistical test identified a significant difference in monthly sales distributions across the three categories.

This project demonstrates the use of Python for data cleaning, statistical analysis, data visualization, and business insights.

## 10. Project Status

**Status: Successfully Completed**
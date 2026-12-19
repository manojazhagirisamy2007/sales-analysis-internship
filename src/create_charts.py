
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "outputs" / "category_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

# Read CSV file
df = pd.read_csv(INPUT_FILE)

# Create output folder if needed
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Bar Chart
plt.figure(figsize=(9, 5))

plt.bar(df["Category"], df["total_sales"])

plt.title("Category-wise Total Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "category_sales_bar.png")
plt.close()

# 2. Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    df["total_sales"],
    labels=df["Category"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Sales Percentage")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "category_sales_pie.png")
plt.close()

print("Charts created successfully!")
print("1. category_sales_bar.png")
print("2. category_sales_pie.png")

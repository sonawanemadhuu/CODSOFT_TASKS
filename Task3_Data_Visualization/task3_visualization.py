
import pandas as pd
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

# Get current folder
folder = Path(__file__).resolve().parent

# Load dataset
csv_path = folder / "cleaned_customers.csv"
df = pd.read_csv(csv_path)

# Clean data
df.columns = df.columns.str.strip()
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["PurchaseAmount"] = pd.to_numeric(
    df["PurchaseAmount"], errors="coerce"
)
df["City"] = df["City"].astype(str).str.strip()

print("Dataset loaded successfully!")
print("Total records:", len(df))

# 1. Customers by City
plt.figure(figsize=(8, 5))
df["City"].value_counts().plot(kind="bar")
plt.title("Number of Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(folder / "customers_by_city.png", dpi=300)
plt.close()
print("1. Customers by City - Saved")

# 2. Purchase Amount Line Chart
purchase_data = df["PurchaseAmount"].dropna()

plt.figure(figsize=(8, 5))
plt.plot(range(1, len(purchase_data) + 1),
         purchase_data, marker="o")
plt.title("Purchase Amount by Customer")
plt.xlabel("Customer Number")
plt.ylabel("Purchase Amount")
plt.tight_layout()
plt.savefig(folder / "purchase_amount_line_chart.png", dpi=300)
plt.close()
print("2. Purchase Amount Line Chart - Saved")

# 3. Customer City Pie Chart
city_data = df["City"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(city_data, labels=city_data.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Customer Distribution by City")
plt.tight_layout()
plt.savefig(folder / "customer_city_pie_chart.png", dpi=300)
plt.close()
print("3. Customer City Pie Chart - Saved")

# 4. Purchase Amount Histogram
plt.figure(figsize=(8, 5))
plt.hist(purchase_data, bins=5, edgecolor="black")
plt.title("Purchase Amount Distribution")
plt.xlabel("Purchase Amount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(folder / "purchase_amount_histogram.png", dpi=300)
plt.close()
print("4. Purchase Amount Histogram - Saved")

# 5. Age vs Purchase Scatter Plot
scatter_data = df.dropna(
    subset=["Age", "PurchaseAmount"]
)

plt.figure(figsize=(8, 5))
plt.scatter(scatter_data["Age"],
            scatter_data["PurchaseAmount"])
plt.title("Age vs Purchase Amount")
plt.xlabel("Age")
plt.ylabel("Purchase Amount")
plt.tight_layout()
plt.savefig(folder / "age_vs_purchase_scatter.png", dpi=300)
plt.close()
print("5. Age vs Purchase Scatter Plot - Saved")

print("\nSUCCESS! All 5 Task 3 charts generated.")


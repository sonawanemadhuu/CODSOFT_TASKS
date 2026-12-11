
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

# Get the folder containing this Python file
folder = Path(__file__).resolve().parent

# Load customer dataset
df = pd.read_csv(folder / "cleaned_customers.csv")

# Convert columns to numeric
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["PurchaseAmount"] = pd.to_numeric(
    df["PurchaseAmount"], errors="coerce"
)

df = df.dropna(subset=["Age", "City", "PurchaseAmount"])

# 1. Customer segmentation by age
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 24, 34, 44, 100],
    labels=["18-24", "25-34", "35-44", "45+"]
)

age_analysis = df.groupby(
    "Age_Group", observed=False
)["PurchaseAmount"].agg(["count", "mean", "sum"])

# 2. Customer analysis by city
city_analysis = df.groupby("City")["PurchaseAmount"].agg(
    ["count", "mean", "sum"]
).sort_values(by="sum", ascending=False)

# 3. Identify customers with highest purchase amounts
top_customers = df.nlargest(5, "PurchaseAmount")[
    ["CustomerID", "Name", "City", "PurchaseAmount"]
]

# Display analysis
print("\nCUSTOMER ANALYSIS")
print("\nAge Group Analysis:")
print(age_analysis)

print("\nCity-wise Analysis:")
print(city_analysis)

print("\nTop 5 Customers by Purchase Amount:")
print(top_customers)

# 4. Create visual reports

# Chart 1: Purchase amount by city
city_analysis["sum"].plot(kind="bar", title="Total Purchase Amount by City")
plt.xlabel("City")
plt.ylabel("Total Purchase Amount")
plt.tight_layout()
plt.savefig(folder / "purchase_by_city.png")
plt.close()

# Chart 2: Purchase amount by age group
age_analysis["sum"].plot(kind="bar", title="Purchase Amount by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Total Purchase Amount")
plt.tight_layout()
plt.savefig(folder / "purchase_by_age_group.png")
plt.close()

# Chart 3: Average purchase by city
city_analysis["mean"].plot(
    kind="bar", title="Average Purchase Amount by City"
)
plt.xlabel("City")
plt.ylabel("Average Purchase Amount")
plt.tight_layout()
plt.savefig(folder / "average_purchase_by_city.png")
plt.close()

# Save analysis report
with open(folder / "Customer_Analysis_Report.txt", "w") as file:
    file.write("CUSTOMER DATA ANALYSIS REPORT\n\n")
    file.write("AGE GROUP ANALYSIS\n")
    file.write(age_analysis.to_string())
    file.write("\n\nCITY-WISE ANALYSIS\n")
    file.write(city_analysis.to_string())
    file.write("\n\nTOP 5 CUSTOMERS BY PURCHASE AMOUNT\n")
    file.write(top_customers.to_string())

print("\nAll 3 charts and the customer analysis report saved successfully!")

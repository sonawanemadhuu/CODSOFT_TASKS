
import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("cleaned_customers.csv")

# Convert columns to correct data types
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["PurchaseAmount"] = pd.to_numeric(
    df["PurchaseAmount"], errors="coerce"
)

print("========== DATASET ==========")

# Display first five rows
print("\nFirst 5 Rows:")
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Dataset information
print("\nDataset Information:")
df.info()

# Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Customer count by city
print("\nCustomers by City:")
print(df["City"].value_counts())

# Purchase amount statistics
print("\nPurchase Amount Statistics:")
print(df["PurchaseAmount"].describe())


# Outlier Detection using IQR Method
def detect_outliers(column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_bound) |
        (df[column] > upper_bound)
    ]

    print(f"\nOutlier Detection for {column}")
    print("Lower Bound:", lower_bound)
    print("Upper Bound:", upper_bound)

    if outliers.empty:
        print("No outliers detected.")
    else:
        print("Outliers:")
        print(outliers[["CustomerID", column]])


detect_outliers("Age")
detect_outliers("PurchaseAmount")


# Average purchase amount by city
print("\nAverage Purchase Amount by City:")
print(df.groupby("City")["PurchaseAmount"].mean())


# Visualization 1: Purchase Amount Distribution
plt.figure(figsize=(8, 5))

plt.hist(
    df["PurchaseAmount"].dropna(),
    bins=5,
    edgecolor="black"
)

plt.title("Purchase Amount Distribution")
plt.xlabel("Purchase Amount")
plt.ylabel("Number of Customers")
plt.tight_layout()


# Visualization 2: Age vs Purchase Amount
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Age"],
    df["PurchaseAmount"]
)

plt.title("Age vs Purchase Amount")
plt.xlabel("Age")
plt.ylabel("Purchase Amount")
plt.tight_layout()


# Visualization 3: Customers by City
plt.figure(figsize=(8, 5))

df["City"].value_counts().plot(kind="bar")

plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()


# Visualization 4: Correlation Heatmap
numeric_df = df[["Age", "PurchaseAmount"]]
correlation = numeric_df.corr()

plt.figure(figsize=(6, 5))

plt.imshow(correlation, cmap="coolwarm")
plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.index)), correlation.index)

plt.title("Correlation Heatmap")

for i in range(len(correlation.columns)):
    for j in range(len(correlation.columns)):
        plt.text(
            j,
            i,
            f"{correlation.iloc[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.tight_layout()

# Display all graphs
plt.show()

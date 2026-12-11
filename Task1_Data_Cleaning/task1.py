
import pandas as pd

# Load dataset
df = pd.read_csv("customers.csv")

print("Original Dataset:")
print(df)

# 1. Remove duplicate records
df = df.drop_duplicates()

# 2. Correct inconsistent city names
df["City"] = df["City"].str.strip().str.title()

# 3. Correct Age values
df["Age"] = df["Age"].replace("twenty", "20")

# Convert Age into numeric format
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# 4. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())

df["City"] = df["City"].fillna("Unknown")

df["PurchaseAmount"] = df["PurchaseAmount"].fillna(
    df["PurchaseAmount"].median()
)

# 5. Convert JoinDate into date format
df["JoinDate"] = pd.to_datetime(df["JoinDate"])

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df)

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("cleaned_customers.csv", index=False)

print("\nCleaned dataset saved successfully!")


import pandas as pd

# Create data
data = {
    "order_id": [1, 2, 3, 3, 4, 5],
    "customer_id": [101, 102, 101, 101, 103, 104],
    "amount": [500, None, 700, 700, 300, 900]
}

# Create CSV file
df = pd.DataFrame(data)
df.to_csv("orders.csv", index=False)

# Load CSV
df = pd.read_csv("orders.csv")

# Check missing values
print("Missing Values:")
print(df.isna().sum())

# Check duplicates
print("\nDuplicates:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Find median
median_value = df["amount"].median()
print("Median used:", median_value)

# Fill missing values
df["amount"] = df["amount"].fillna(median_value)

# Change data types
df["amount"] = df["amount"].astype(int)
df["order_id"] = df["order_id"].astype(str)

# Group and aggregate
result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

print("\nFinal Result:")
print(result)

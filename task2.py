
import pandas as pd

# Read CSV file
df = pd.read_csv("employees.csv")

# Display all employees
print("Employee Details:")
print(df)

# Display first 5 rows
print("\nFirst 5 Employees:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Salary statistics
print("\nSalary Statistics:")
print(df["salary"].describe())
import pandas as pd

# Read CSV file
df = pd.read_csv("employees.csv")

# Display all employees
print("Employee Details:")
print(df)

# Display first 5 employees
print("\nFirst 5 Employees:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Salary statistics
print("\nSalary Statistics:")
print(df["salary"].describe())
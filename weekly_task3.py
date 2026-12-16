
import numpy as np

# Create marks array: 4 students and 3 subjects
marks = np.array([
    [85, 90, 78],
    [75, 88, 82],
    [92, 95, 89],
    [68, 72, 80]
])

print("Original Marks:")
print(marks)

print("\nArray Shape:", marks.shape)

# Student averages
student_avg = np.mean(marks, axis=1)
print("\nStudent Averages:")
print(student_avg)

# Subject averages
subject_avg = np.mean(marks, axis=0)
print("\nSubject Averages:")
print(subject_avg)

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("\nMarks After Grace Marks:")
print(grace_marks)

# Weighted scores
weights = np.array([0.4, 0.35, 0.25])
weighted_scores = np.dot(grace_marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)
import numpy as np
import pandas as pd

# TASK 3 - PANDAS DATA CLEANING

print("\n========== PANDAS ==========")

# Load employee data
df = pd.read_csv("employees.csv")

print("\nOriginal Data:")
print(df)

# Add 2 missing salaries
df.loc[1, "salary"] = np.nan
df.loc[4, "salary"] = np.nan

# Add one duplicate row
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

# Dataset information
print("\nDataset Information:")
df.info()

print("\nStatistical Description:")
print(df.describe())

# loc
print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

# iloc
print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])

# Filtering
print("\nSalary above 50000:")
print(df[df["salary"] > 50000])

# Fill missing salaries with median
df["salary"] = df["salary"].fillna(df["salary"].median())

# Remove duplicates
df = df.drop_duplicates()

# Correct data types
df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)

print("\nCleaned Data:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

# Save cleaned file
df.to_csv("cleaned_employees.csv", index=False)

print("\nPandas completed successfully!")

# TASK 3 - GROUPBY AND MERGE

print("\n========== GROUPBY AND MERGE ==========")

# Create departments.csv
departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Arun", "Priya", "Rahul", "Karthik", "Meena"],
    "budget": [500000, 300000, 800000, 600000, 200000]
})

departments.to_csv("departments.csv", index=False)

# Department statistics
summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Statistics:")
print(summary)

# Merge - Inner join
inner = pd.merge(df, departments, on="department", how="inner")
print("\nInner Join:")
print(inner)

# Merge - Left join
left = pd.merge(df, departments, on="department", how="left")
print("\nLeft Join:")
print(left)

# Merge - Outer join
outer = pd.merge(df, departments, on="department", how="outer")
print("\nOuter Join:")
print(outer)

# Department with no employees
empty_departments = outer[outer["id"].isna()]["department"].unique()
print("\nDepartments with no employees:")
print(empty_departments)

# TASK 3 - MATPLOTLIB CHARTS

import matplotlib.pyplot as plt

# 1. Bar Chart
avg_salary = df.groupby("department")["salary"].mean()

plt.figure()
avg_salary.plot(kind="bar", label="Average Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

# 2. Histogram
plt.figure()
plt.hist(df["salary"], bins=5, label="Employee Salaries")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("histogram.png")
plt.close()

# 3. Scatter Plot
plt.figure()
plt.scatter(df["id"], df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.close()

# 4. Line Chart
plt.figure()
plt.plot(df["id"], df["salary"], marker="o",
         label="Employee Salary")
plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

print("\nAll four charts saved successfully!")

print("\nInsights:")
print("1. Bar: Compares average salary across departments.")
print("2. Histogram: Shows the distribution of salaries.")
print("3. Scatter: Shows salary differences between employees.")
print("4. Line: Shows salary variation by employee ID.")

print("\nWEEKLY TASK 3 COMPLETED!")

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).parent
df = pd.read_csv(BASE_DIR / "data" / "employees.csv")

# Create reports folder
reports = BASE_DIR / "reports"
reports.mkdir(exist_ok=True)

# 1. Bar Chart - Average Salary by Department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.bar_label(bars, fmt="%.0f")
plt.tight_layout()
plt.savefig(reports / "bar_chart.png")
plt.close()

# 2. Histogram - Salary Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(reports / "salary_histogram.png")
plt.close()

# 3. Scatter Plot - ID vs Salary
plt.figure(figsize=(8, 5))

for department in df["department"].unique():
    data = df[df["department"] == department]
    plt.scatter(data["id"], data["salary"], label=department)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig(reports / "scatter_plot.png")
plt.close()

# 4. Line Chart - Monthly Sales
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(reports / "line_chart.png")
plt.close()

print("All 4 charts created successfully!")
print("Charts saved in:", reports)

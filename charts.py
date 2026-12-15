
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("employees.csv")

# 1. Bar Chart: Average salary by department
avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.bar_label(bars, fmt="%.2f")

plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()


# 2. Histogram: Salary distribution
plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("histogram.png")
plt.close()


# 3. Scatter Plot: Employee ID vs Salary
plt.figure(figsize=(8, 5))

for department in df["department"].unique():
    data = df[df["department"] == department]

    plt.scatter(
        data["id"],
        data["salary"],
        label=department
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.savefig("scatter_plot.png")
plt.close()


# 4. Line Chart: Monthly Sales
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o", label="Monthly Sales")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()

plt.tight_layout()
plt.savefig("line_chart.png")
plt.close()

print("All 4 charts created successfully!")
print("Hello World")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("charts", exist_ok=True)


# --------------------------------
# 1. NUMPY ARRAY
# --------------------------------

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

print("\n--- NUMPY ---")

print("Marks Array:")
print(marks)

print("Shape:", marks.shape)

print("Student averages:", marks.mean(axis=1))

print("Subject averages:", marks.mean(axis=0))


grace_marks = marks + 5

print("Marks after grace marks:")
print(grace_marks)

weights = np.array([0.5, 0.3, 0.2])

weighted_scores = np.dot(marks, weights)

print("Weighted scores:", weighted_scores)


# --------------------------------
# 2. PANDAS DATA LOADING
# --------------------------------

print("\n--- PANDAS ---")

df = pd.read_csv("employees.csv")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataFrame Info:")
df.info()

print("\nDescription:")
print(df.describe())


print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])


print("\nChennai Employees:")
print(df[df["city"] == "Chennai"])

print("\nEmployees with salary above 50000:")
print(df[df["salary"] > 50000])


# --------------------------------
# 3. DATA CLEANING
# --------------------------------

print("\n--- DATA CLEANING ---")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())


median_salary = df["salary"].median()

df["salary"] = df["salary"].fillna(median_salary)

print("\nAfter filling missing salaries:")
print(df)


df = df.drop_duplicates()


df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(float)
df["name"] = df["name"].astype(str)
df["department"] = df["department"].astype(str)
df["city"] = df["city"].astype(str)

print("\nCleaned Data:")
print(df)

print("\nCorrected Data Types:")
print(df.dtypes)


# --------------------------------
# 4. GROUPBY AND AGGREGATION
# --------------------------------

print("\n--- GROUPBY ---")

department_summary = df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print(department_summary)


# --------------------------------
# 5. MERGE
# --------------------------------

print("\n--- MERGE ---")

departments = pd.read_csv("departments.csv")


inner_join = pd.merge(
    df, departments, on="department", how="inner"
)

print("\nInner Join:")
print(inner_join)

left_join = pd.merge(
    df, departments, on="department", how="left"
)

print("\nLeft Join:")
print(left_join)


outer_join = pd.merge(
    df, departments, on="department", how="outer"
)

print("\nOuter Join:")
print(outer_join)

employee_departments = df["department"].unique()

empty_departments = departments[
    ~departments["department"].isin(employee_departments)
]

print("\nDepartments with no employees:")
print(empty_departments)




print("\n--- MATPLOTLIB ---")


plt.figure(figsize=(8, 5))

department_summary["average_salary"].plot(
    kind="bar", label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.close()

print("Bar Chart Insight: IT department has the highest average salary.")



plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, label="Salary Distribution")

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.close()

print("Histogram Insight: The histogram shows the distribution of employee salaries.")


plt.figure(figsize=(8, 5))

plt.scatter(df["id"], df["salary"], label="Employee Salary")

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.close()

print("Scatter Insight: The scatter plot shows the salary of each employee.")



plt.figure(figsize=(8, 5))

plt.plot(
    df["id"], df["salary"],
    marker="o",
    label="Employee Salary"
)

plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.close()

print("Line Chart Insight: The line chart shows salary changes across employee IDs.")


print("\nAll 4 charts saved successfully in charts folder!")

print("\nTASK COMPLETED SUCCESSFULLY!")




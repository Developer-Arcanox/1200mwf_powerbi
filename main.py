import pandas as pd

# Sample DataFrame
data = {
    "Department": ["HR", "IT", "HR", "IT", "Finance"],
    "Employee": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Salary": [50000, 60000, 55000, 65000, 70000],
    "Age": [23, 34, 45, 56, 23],
}

df = pd.DataFrame(data)

# df_department = df.groupby(["Department", "Employee"])["Salary"].sum()

df_department = df.groupby("Department").agg(
    {
        "Salary": ["sum", "mean"],
        "Age": "mean",
    }
)

print(df_department)

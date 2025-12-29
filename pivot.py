import pandas as pd

data = {
    "Department": ["HR", "IT", "HR", "IT", "Finance"],
    "Employee": ["Alice", "David", "Charlie", "David", "Eve"],
    "Salary": [50000, 60000, 55000, 65000, 70000],
    "Age": [23, 34, 45, 56, 23],
}

df = pd.DataFrame(data)

# df_pivot = df.pivot_table("Salary", index="Employee", columns="Department")

# print(df_pivot)


df_crosstab = pd.crosstab(df["Department"], df["Employee"])

print(df_crosstab)

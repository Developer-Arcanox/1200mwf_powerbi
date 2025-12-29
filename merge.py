import numpy as np
import pandas as pd


df1 = pd.DataFrame(
    {
        "ID": [1, 2, 3],
        "Name": ["Alice", "Bob", "Charlie"],
    }
)
df2 = pd.DataFrame(
    {
        "ID": [1, 2, 4],
        "Salary": [50000, 60000, 70000],
    }
)



# df_merge = pd.merge(df1, df2, how="inner", on="ID")

# print(df_merge)


# df1.set_index("ID", inplace=True)
# df2.set_index("ID", inplace=True)

# df_merge = df1.join(df2, how="outer")

# # print(df1)
# print(df_merge)

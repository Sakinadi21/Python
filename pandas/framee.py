# DataFrame = A tabular data structure with rows and columns (2 dimensional)
# similar to an Excel spreadsheet or SQL table

import pandas as pd

data = {
    "Name": ["John", "Anna", "Peter", "Linda"],
    "Age": [28, 24, 35, 32]
}

# FIX: create df before using it
df = pd.DataFrame(data)

# Add a new column
df["job"] = ["Engineer", "Doctor", "Artist", "Teacher"]
print(df)

# FIX: correct DataFrame creation for new rows
new_row = pd.DataFrame({
    "Name": ["James", "Sara"],
    "Age": [30, 27],
    "job": ["Lawyer", "Designer"]
}, index=["emp 4", "emp 5"])

# Add new rows
df = pd.concat([df, new_row])

# (keeping your flow) recreate df again
df = pd.DataFrame(data)
print(df)

# Create DataFrame with custom index
df = pd.DataFrame(data, index=["a", "b", "c", "d"])
print(df)

# Access row using label
print(df.loc["a"])

# Access row using position
print(df.iloc[2])
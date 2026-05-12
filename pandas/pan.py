import pandas as pd

# Creating a simple list
data = [1, 2, 3]

# Creating a Pandas Series from list (default index starts from 0)
series = pd.Series(data)
print(series)

# Creating another list with float values
data1 = [100.1, 102.2, 104.3]

# Creating Series with custom index labels
series = pd.Series(data1, index=["a", "b", "c"])
print(series)

# Creating Series with more descriptive index labels
series = pd.Series(data1, index=["apartment #1", "apartment #2", "apartment #3"])
print(series)

# Updating value using label (loc → label-based indexing)
series.loc["apartment #1"] = 200

# Accessing value using label
print(series.loc["apartment #1"])

# Accessing value using position (iloc → index-based indexing)
print(series.iloc[2])

# FIX: data length must match index length
data = [1, 2, 3, 4, 5]

# Creating Series with matching data and index
series = pd.Series(data, index=["a", "b", "c", "d", "e"])

# Filtering values greater than or equal to 2
print(series[series >= 2])

# NOTE:
# series >= 200 would return empty here because no values meet the condition
import pandas as pd
#aggregate functions = Reduces a set of values into a single summary value 
                        # used to summarize and analyze data 
                        # often used with the groupby() function
#whole dataframe
df=pd.read_csv("pandas\cson\data.csv")
print(df.mean(numeric_only=True)) # mean of numeric columns
print(df.sum(numeric_only=True)) # sum of numeric columns
print(df.min(numeric_only=True)) # minimum of numeric columns
print(df.max(numeric_only=True)) # maximum of numeric columns
print(df.std(numeric_only=True)) # standard deviation of numeric columns
print(df.count()) # count of non-null values in each column
print(df.describe()) # summary statistics of numeric columns
#Single columns
print(df["Height"].mean()) # mean of Height column
print(df["Height"].sum()) # sum of Height column
print(df["Height"].min()) # minimum of Height column
print(df["Height"].max()) # maximum of Height column
print(df["Height"].std()) # standard deviation of Height column
print(df["Height"].count()) # count of non-null values in Height column
print(df["Height"].describe()) # summary statistics of Height column
print(df)
group=df.groupby("Type1") # group by Type1 column
print(group["Height"].mean()) # mean of Height column for each group
print(group["Height"].sum()) # sum of Height column for each group
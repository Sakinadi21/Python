import pandas as pd
# df = pd.read_csv("pandas\cson\data.csv")  # Read CSV file
# print(df)                     # Display DataFrame
# print(df.to_string())
df=pd.read_json("pandas\cson\data.json")
# print(df)                     # Display DataFrame
# print(df.to_string())
#selection by column
# print(df["Name"])  
# print(df["Name"].to_string())      
# print(df["Weight"].to_string())
# print(df[["Name","Weight","Height"]].to_string())
#selection by row
# print(df[0:3])  # Select first 3 rows
# print(df[2:5])  # Select rows from index 2 to 4
#print(df.loc["Pikachu"])
print(df.iloc[0:11:2,0:3])  # Select every 2nd row and first 3 columns
import pandas as pd
#cleaning data = process of identifying and correcting or removing errors, inconsistencies, and inaccuracies in a dataset
#whole dataframe ...the process of fixing or removing incorrect or irrelevant data. ~75% of work done with Pandas in data cleaning
df=pd.read_csv("pandas\cson\data.csv")
# #1. Drop irrelevant columns
# df = df.drop(columns=["Legendary","No"])
# #2. Handle missing values
# df=df.dropna(subset=["Type2"])
# df=df.fillna({"Type2":"None"})

#3. Fix inconsistent data
df["Type1"]=df["Type1"].replace({"Grass":"GRASS",
                                         "Fire":"FIRE",
                                         "Water":"WATER"}) 
#4. Standardize data
df["Name"]=df["Name"].str.lower() # convert Name column to lowercase
#5.Fix data types
df["Legendary"]=df["Legendary"].astype(bool) # convert Legendary column to boolean
#6. Remove duplicates
df=df.drop_duplicates() # remove duplicate rows
print(df.to_string()) # print the cleaned dataframe
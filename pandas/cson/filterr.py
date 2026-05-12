import pandas as pd
df=pd.read_csv("pandas\cson\data.csv")
#Filtering = Keeping the rows that match a certain condition
tall_pokemon=df[df["Height"]>=2]
print(tall_pokemon)  # Display the filtered DataFrame
print(tall_pokemon.to_string())
heavy_pokemon=df[df["Weight"]>=100]
print(heavy_pokemon)  # Display the filtered DataFrame
legandary_pokemon=df[df["Legendary"]==True]
print(legandary_pokemon)  # Display the filtered DataFrame
water_pokemon=df[df["Type 1"]=="Water" | df["Type 2"]=="Water"]
print(water_pokemon)  # Display the filtered DataFrame
ff_pokemon=df[(df["Type 1"]=="Fire") & (df["Type 2"]=="Flying")]
print(ff_pokemon)  # Display the filtered DataFrame
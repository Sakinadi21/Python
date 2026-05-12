import pandas as pd
calories={"Day 1": 1750, "Day 2": 1800, "Day 3": 1900}
series=pd.Series(calories)
print(series.loc["Day 1"])
series.loc["Day 2"]+=500
print(series.loc["Day 2"])
print(series)
print(series[series >= 2000])
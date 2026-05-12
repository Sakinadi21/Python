import matplotlib.pyplot as plt  # type: ignore
import pandas as pd  # type: ignore

df = pd.read_csv("data.csv")

if "Type1" in df.columns:
    type_count = df["Type1"].value_counts().sort_values(ascending=True)

    plt.figure(figsize=(8, 5))
    plt.bar(type_count.index.astype(str), type_count.values)

    plt.xlabel("Type1")
    plt.ylabel("Count")
    plt.title("Type1 Distribution")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()
else:
    print("Column 'Type1' not found in dataset.")
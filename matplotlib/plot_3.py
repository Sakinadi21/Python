import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore

x=np.array([2023, 2024, 2025, 2026])
y1=np.array([17, 23, 38, 5])
y2=np.array([17, 23, 30, 20])
y3=np.array([13, 25, 20, 30])
plt.title("Class size",fontsize=20,
          fontweight="bold",
          family="Arial")
plt.xlabel("Year",fontsize=15,
           fontweight="bold",
           family="Arial",
           color="#2dbefc")
plt.ylabel("Students",fontsize=15,
           fontweight="bold",
           color="#2dbefc")
plt.tick_params(axis="both",
                color="#2dbefc")

plt.plot(x, y1)
plt.plot(x, y2)
plt.plot(x, y3)
plt.xticks(x)
plt.show()
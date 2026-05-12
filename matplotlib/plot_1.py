import matplotlib.pyplot as plt # type: ignore
import numpy as np # type: ignore
x=np.array([2023,2024,2025,2026])
y=np.array([15,25,30,20])

plt.plot(x,y,marker=".",
         markersize=30,
         markerfacecolor="#1cd3fc",
         markeredgecolor="#1cd3fc",
         linestyle="dashed",
         linewidth=4,
         color="#1c5bfc")
plt.show()
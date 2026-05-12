import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore

x = np.array([2023, 2024, 2025, 2026])
y1 = np.array([17, 23, 38, 5])
y2 = np.array([17, 23, 30, 20])
y3 = np.array([13, 25, 20, 30])

line_style = dict(
    marker=".",
    markersize=30,
    markerfacecolor="#1cd3fc",
    markeredgecolor="#1cd3fc",
    linestyle="solid",
    linewidth=4
)

plt.plot(x, y1, color="#1c5bfc", **line_style)
plt.plot(x, y2, color="#4a6fcd", **line_style)
plt.plot(x, y3, color="#8a9df0", **line_style)

plt.show()
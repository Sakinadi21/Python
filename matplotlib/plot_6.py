import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
#BarChart = Circular chart divided into slices to show percentage of data. Each slice represents a category, and the size of the slice is proportional to the percentage of that category in the whole dataset.
#Good for visualizing distribution among categories.
categories=["Freshman","Sophomore","Junior","Senior"]
values=np.array([320,215,275,225])
plt.pie(values,labels=categories,autopct="%1.1f%%",colors=["#1c5bfc","#4a6fcd","#8a9df0","#b3c7f9"],explode=[0.1,0,0,0],shadow=True,startangle=90)
plt.title("Class distribution")
plt.show()
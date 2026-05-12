import matplotlib.pyplot as plt # type: ignore
import numpy as np # type: ignore
#Barchart()=A bar chart is a graphical representation of data that uses rectangular bars to represent the values of different categories. The length of each bar is proportional to the value it represents, making it easy to compare different categories visually.
categories=np.array(["Grains","Vegetables","Fruits","Dairy,","Meat","Protein"])
values=np.array([20,15,10,5,25,30])
plt.bar(categories,values,color="#1c5bfc")
plt.xlabel("Food groups")
plt.ylabel("Values")
plt.title("Food Group Distribution")

plt.show()
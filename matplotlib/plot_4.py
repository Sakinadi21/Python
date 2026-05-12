import matplotlib.pyplot as plt # type: ignore
import numpy as np # type: ignore

#grid()=Helps make plots easier to read by adding reference lines to the plot.
x=[1,2,3,4,5]
y=[5,10,15,20,25]
plt.grid(axis="y",
         linewidth=2,
         color="lightgray",
         linestyle="dashed")
plt.plot(x,y) # Add grid lines to the 
plt.show()

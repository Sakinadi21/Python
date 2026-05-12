import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore

#scatter graph= shows  the relationship between two variables. Each point represents an observation, with its position determined by the values of the two variables. It helps identify patterns, trends, and correlations in data.
#helps to identify a correlation (+,-,none)
#Example:Study hours vs. Test scores, Height vs. Weight, Age vs. Income
x1=np.array([0,1,2,3,4,5,6,7,8,9])#hours studied
y1=np.array([50,55,60,65,70,75,80,85,90,95])#test scores
x2=np.array([0,1,2,2,4,6,6,7,8,9])
y2=np.array([50,52,58,62,68,72,78,82,88,92])
plt.scatter(x1,y1,color="skyblue",alpha=0.5,
                s=200,label="Student A")
plt.scatter(x2,y2,color="lightcoral",alpha=0.5,
                s=100,label="Student B")
plt.title("Study hours vs. Test scores")
plt.xlabel("Hours studied")
plt.ylabel("Test scores")
plt.legend()
plt.show()
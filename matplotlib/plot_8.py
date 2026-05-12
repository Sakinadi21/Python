import matplotlib.pyplot as plt  # type: ignore
import numpy as np  # type: ignore
#Histogram = A graphical representation of the distribution of qualitative data. 
# It is created by dividing the data into intervals (bins) and counting the number of data points that fall into each bin.
#  The height of each bar in the histogram represents the frequency or count of data points in that bin.
#they group values into bins(intervals)
#and counts how many fall in each range
scores=np.random.normal(loc=800,scale=10,size=100)
scores=np.clip(scores,0,100)
plt.hist(scores,bins=10,
         color="lightgreen",
         edgecolor="black")
plt.title("Test score distribution")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()


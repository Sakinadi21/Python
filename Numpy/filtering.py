import numpy as np # type: ignore
# Filtering = Refers to the process of selecting elements 
#             from an array that match a given condition

ages =np.array([[21,11,17,19,20,45,14,17,20],
                [39,19,47,9,45,89,12,78,6]])
teenagers =ages[ages<18]
adults=ages[(ages>=18) & (ages<65)]
print(adults)
print(teenagers)
evens=ages[ages%2==0]
print(evens)
odds=ages[ages%2!=0]
print(odds)
adults=np.where(ages>=18,ages,0)
print(adults)
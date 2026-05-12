import numpy as np # pyright: ignore[reportMissingImports]
array = np.array([[['A','B','C'], ['D','E','F'], ['G','H','I']],
                  [['J','K','L'], ['M','N','O'], ['P','Q','R']],
                  [['S','T','U'], ['V','W','X'], ['Y','Z','I']]])
print(array.ndim) #ndim=umber of dimension
array2=np.array([['A','B','C'],
                ['D','E','F'],
                ['G','H','I']])
print(array2.ndim)
array1=np.array(['AB'])
print(array1.ndim)
print(array[0][0][0])
print(array[0,1,2]) #layer,row,col
#multidimensional indexing is faster than chain indexing

word = array[0,0,0]+array[2,0,0]+array[2,0,0]
print(word)

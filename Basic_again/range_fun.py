"""range functions returns a sequence of numbers,starting from 0 by default,and 
and increments by 1(by default),and stops before a specified number.
range(start? ,stop,step?)
"""

# # print(range(5))
# seq=range (10)
# for i in seq:
#     print(i)


# for i in range(10) : #range stop
#     print (i)

# for i in range(2,10) : #range(start,stop)
#     print(i)

# for i in range(2,101,2) : #range(start,stop,step)
#     print(i)


# for i in range(1,100,2) : #range(start,stop,step)
#     print(i)

# for i in range(100,0,-1):
#     print(i)



n=int(input("enter number : "))
for i in range(1,11):
    print(n*i)
#loops are used for sequential traversal.For traversing list ,string,tuples etc

# nums =[1,2,3,4,5]
# for val in nums:
#     print(val)

# veggies=["potato","tomatoo","lattus","ladyfinger","cucumber"]
# for val in veggies:
#         print(val)

# tup=(1,2,3,4,5,6,7,8,9,0)
# for num in tup:
#     print(num)


# str="Sakiba"

# for char in str:
#     print(char) 


str=input("enter name : ")

for char in str:
    if(char=='o'):
        print("o found")  #one character
        break
    print(char)
    # print(str) # full string
else:
    print("Null")



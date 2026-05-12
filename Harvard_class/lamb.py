lambda num : num * 2
multiply = lambda a , b : a * b
print(multiply(2,4))

numbers = [1,2,3]
result = map(lambda a:a*2,numbers)
print(list(result))

numbers =[1,2,3,4,5,6]
# def isEven(n):
#     return n%2==0
# result=filter(isEven,numbers)
result = filter(lambda n:n%2==0,numbers)
print(list(result))
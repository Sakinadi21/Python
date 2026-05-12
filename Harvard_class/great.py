num1=int(input ("enter 1st number:"))
num2=int(input ("enter 2nd number:"))
num3=int(input ("enter 3rd number:"))

if(num1>num2 and num1>num3):
    print("1st number is greatest which is ",num1)
elif(num2>num1 and num2>num3):
    print("2nd number is greatest which is ",num2)
else:
    print("3rd number is greatest which is",num3)


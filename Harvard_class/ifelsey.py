"""
if(condition):
    statement1
elif(condition):
    statement2
else:
    StatementN
"""

age=int(input("age :"))
if(age>10 and age<18):
    print("baby")
elif(age>18 and age<25):
    print("teneager")
elif(age>25 and age<50):
    print("young")
elif(age>50):
    print("middleager")    
else:
    print("old") 

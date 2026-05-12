#if statement = execute some code only if a condition is true 
#               they allow for basic decision-making 
#               (if,elif,else)


age=int(input("Enter your age: "))
has_ticket=True
price=10.00
if age  >=65 :
    print("You are a senior citizen")
    print(f"The ticket price for an adult is ${price * .75}")
elif age >=18:
    print("You are an adult")
    print(f"The ticket price for an adult is ${price}")
elif age <0:
    print("You haven't born yet")
elif age==0:
    print("You were just born")
else:
    print("You are a child")
    print(f"The ticket price for an adult is ${price * .5}")
    if has_ticket:
        print("you may enter,you havbe a ticket")
    else:
        print("You need to buy a ticket") 
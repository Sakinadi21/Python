#logical operators = evaluate multiple conditions (or,not,and)
#                     or = at least one condition must be True
#                     and = both conditions must be true
#                     not = inverts the condition (not False,not True)

temp=25
is_raining = False
is_sunny= True
if temp>35 or temp <0 or is_raining:
    print("the outdoor event is cancelled")
else:
    print("the outdoor event is still scheduled")
if temp >=28 and is_sunny:
    print("It is Not outside")
    print("It is sunny")
elif (temp<=0 and is_sunny):
    print("It is COLD outside")
    print("It is sunny")#logical operators = evaluate multiple conditions (or,not,and)
#                     or = at least one condition must be True
#                     and = both conditions must be true
#                     not = inverts the condition (not False,not True)

temp=-5
is_sunny= True
if temp >=28 and is_sunny:
    print("It is Not outside")
    print("It is sunny")
elif (temp<=0 and is_sunny):
    print("It is COLD outside")
    print("It is sunny")
elif 28> temp>0 and is_sunny:
    print("It is WARM outside")
    print("It is sunny")
elif temp>= 28 and not is_sunny:
    print("It is WARM outside")
    print("It is sunny")
elif temp<= 0  and not is_sunny:
    print("It is COLD  outside")
    print("It is cloudy")
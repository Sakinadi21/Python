count = 0
while count < 10:
    print("The condition is True")
    count = count + 1

print("After the loop")

items=[1,2,3,4]
for item in items:
    print(item)

for item in enumerate(items):
    print(item)

for item in range(15):
    print(item)

items=["bee","syd","quincy"]
for index, item in enumerate(items):
    print(index,item)


items =[1,2,3,4]
for item in items:
    if item ==2:
        continue
    print(item)
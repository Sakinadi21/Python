items =["Roger",1,"Syd",True,"Quincy",7]

items[1:1]=["Test1","Test2"]
print(items)

item=["Roger","Syd","Bee","Quincy"]
item.sort()
print(item)

print(sorted(items,key=str.lower))
print(items)

itemscopy=items[:]
items.sort(key=str.lower)
print(items)
print(itemscopy)
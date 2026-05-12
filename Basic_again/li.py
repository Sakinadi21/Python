#list [] = mutable,most flexible
#tuple() = immutable, faster
#Set {} = mutable (add/remove),unordered,
#         no duplications, best for membership testing
# fruits =["apple","orange","banana","coconut"]
fruits ={"apple","orange","banana","coconut"}
if "apple" in fruits:
    print("apple was found")
else:
    print("apple was not found")
fruits.append("mango")
fruits.remove("banana")
fruits.pop(0)
# fruits.clear()
for fruit in fruits:
    print(fruit,end=" ")
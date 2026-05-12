#set is the collection of the unordered items
"""
Each element in the set must be unique & immutable"""
collection ={1,2,3,4,"hello","world"}
print(collection)
print(type(collection))
collection1 ={1,2,3,4,"hello","world",2,2,"world"}
#repeated elements stored only once,so it resolved
print(collection1)
print(len(collection1))

collection2={} #empty dicitionary
print(type(collection2))
collection3=set() #empty set;syntax
print(type(collection3))

collection3.add(1)
collection3.add(2)
collection3.add(2)
collection3.add("Sakiba")
collection3.remove(1)
print(len(collection))
print(collection3)
#unhashable ->dictionary,list,set

collection4={"hello","world","here","is","Saki"}
print(collection4.pop())
print(collection4.pop())
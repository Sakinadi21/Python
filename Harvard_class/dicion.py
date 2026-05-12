#Dictionaries are used to store data values in key:value pairs
#They are unordered, mutable(changeable) & don't allow duplicate keys
#dict["key"]="value"
info ={
    "name" : "Sakiba Belal",
    "subjects" : ["C","Java","Python"],
    "topics" :("dict","set"),
    "age" : 20,
    "is_adult":False,
    12.99 : 94.4

}

print(info["name"])
print(info["topics"])
print(info["subjects"])
print(info[12.99])

null_dict={}
print(null_dict)
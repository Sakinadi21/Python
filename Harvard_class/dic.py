#Dictionaries

dog = {"name": "Roger","age":9,"color":green }
dog["name"] ="Syd"
print(dog)
print(dog.get("color","brown"))
print(dog.pop("name"))
print(dog)
print(list(dog.keys()))
print(list(dogs,values()))
print(list(dog.items()))
print(len(dog))

dog["favourite food"]="Meat"
del dog['color']
dogCopy = dog.copy()
print(dog)
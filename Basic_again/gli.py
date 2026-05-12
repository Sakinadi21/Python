fruits = {"apple","pineapple","guava","mango","banana","coconut"}
fruit = input("Enter a fruit to search for: ")
if fruit in fruits:
    print(f"{fruit} was found")
else:
    print(f"{fruit} was not found")
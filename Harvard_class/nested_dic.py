student={
    "name" : "Sakiba Belal",
    "subjects" : {
        "phy":97,
        "chm":92,
        "bio":90
    }
}

#nested dictionary
print(student["subjects"])
print(student["subjects"]["chm"])  #no comma,92
print(student["subjects"],["chm"])

print(len(student))
print(list(student.keys()))
print(list(student.values()))

pairs =list(student.items())
print(pairs[0])
# print("BEFORE")
# print(student["name2"]) #error
# print(student.get("name2")) #no error->None
# print("AFTER")

new_dict={"name":"Sakiba Belal","age":16}
student.update(new_dict)
print(student)
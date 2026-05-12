marks={}

x=int(input("enter phy:"))
marks.update({"phy": x})
x=int(input("enter math:"))
marks.update({"math": x})
x=int(input("enter chm:"))
marks.update({"chm": x})

print(marks)
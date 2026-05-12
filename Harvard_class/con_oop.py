# class Student:
#     name="Sakiba"
#     def __init__(self):
#         print("adding new student in Database..")

# s1=Student()#creating class
class Student:
    college_name = "City College"
    name = "anonymous" #class attr

    # parameterized constructor
    def __init__(self, fullname, marks):
        self.name = fullname #obj attr > class attr
        self.marks = marks
        print("adding new student in Database")
#method
    def welcome(self):
        print("welcome student", self.name)

    def hello(self):
        print("hello",self.name)

    def get_marks(self):
        return self.marks
s1 = Student("Sakiba", 100)
print(s1.name, s1.marks)
s1.welcome()
print(s1.get_marks())
s2 = Student("Nura", 99)
print(s2.name, s2.marks)
print(Student.college_name)
print(s1.name)
print(s1.hello())
print(s2.get_marks())

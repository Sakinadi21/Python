class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print("Role =", self.role)
        print("Dept =", self.dept)
        print("Salary =", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "IT", 76000)

    def showEngineerDetails(self):
        print("Name =", self.name)
        print("Age =", self.age)
        self.showDetails()

# Create an Engineer object
engg1 = Engineer("Sakiba Belal", 20)
engg1.showEngineerDetails()

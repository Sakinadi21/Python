class Person:
    name = "anonymous"

    def changeName(self,name):
        # self.name = name
        self.__class__.name="Sakiba"
    @classmethod
    def changeName(cls,name):
        cls.name = name
        
p1=Person()
p1.changeName("Sakiba Belal")
print(p1.name)
print(Person.name)
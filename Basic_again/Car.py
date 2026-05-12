class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod
    def stop():
        print("car stopped..")

class ToyotaCar(Car):
    def __init__(self,name):
        self.name = name\

class Fortuner(ToyotaCar):
    def __init__(self, brand):
        self.brand = brand
    
car1 = ToyotaCar("fortuner")
car2 = ToyotaCar("prius")

print(car1.start())
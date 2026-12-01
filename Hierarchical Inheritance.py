
class Vehicle:  # Parent class
    def info(self):
        print("This is Vehicle")


class Car(Vehicle):  # Child 1
    def car_info(self, name):
        print("Car name is:", name)


class Truck(Vehicle):  # Child 2
    def truck_info(self, name):
        print("Truck name is:", name)


# Creating Car object
obj1 = Car()
obj1.info()
obj1.car_info("BMW")


# Creating Truck object
obj2 = Truck()
obj2.info()
obj2.truck_info("Ford")

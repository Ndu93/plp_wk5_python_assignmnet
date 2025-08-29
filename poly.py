#Activity 2: Polymorphism Challenge! 🎭

#Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).

# PARENT CLASS
class Vehicle:
    def move(self):
        pass

# CHILD CLASSES
class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"

class Bike(Vehicle):
    def move(self):
        return "Pedaling 🚴"

# CREATE OBJECTS
vehicles = [Car(), Plane(), Boat(), Bike()]

# TEST POLYMORPHISM
for vehicle in vehicles:
    print(vehicle.move())
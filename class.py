#Design Your Own Class! 🏗️
#Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#Add attributes and methods to bring the class to life!
#Use constructors to initialize each object with unique values.
#Add an inheritance layer to explore polymorphism or encapsulation.


# PARENT CLASS: Superhero (Base class)
class Superhero:
    def __init__(self, name, power, secret_identity):
        self.name = name
        self.power = power
        self.__secret_identity = secret_identity  # Private attribute (encapsulation)
    
    def use_power(self):
        return f"{self.name} uses {self.power}!"
    
    def reveal_identity(self):
        return f"My secret identity is {self.__secret_identity}"

# CHILD CLASS: FlyingHero (Inherits from Superhero)
class FlyingHero(Superhero):
    def __init__(self, name, power, secret_identity, max_speed):
        super().__init__(name, power, secret_identity)
        self.max_speed = max_speed  # New attribute
    
    def use_power(self):  # Method overriding (polymorphism)
        return f"{self.name} soars at {self.max_speed} mph with {self.power}!"

# CHILD CLASS: TechHero (Inherits from Superhero)
class TechHero(Superhero):
    def __init__(self, name, power, secret_identity, gadget):
        super().__init__(name, power, secret_identity)
        self.gadget = gadget  # New attribute
    
    def use_gadget(self):  # New method
        return f"{self.name} deploys {self.gadget}!"

# CREATE OBJECTS
superman = FlyingHero("Superman", "super strength", "Clark Kent", 2000)
iron_man = TechHero("Iron Man", "arc reactor", "Tony Stark", "repulsor beams")

# TEST THE HEROES
print(superman.use_power())          # Polymorphism - different behavior
print(iron_man.use_power())          # Uses parent class method
print(iron_man.use_gadget())         # Unique to TechHero
print(superman.reveal_identity())    # Encapsulation - controlled access

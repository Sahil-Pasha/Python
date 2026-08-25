# class Employee:
#     def __init__(self, id, name):
#         self.id = id
#         self.name = name

#     def showDetails(self):
#         print(f"The name of the Employee: {self.name} with id: {self.id}")


# class Programmer(Employee):
#     def showLanguage(self):
#         print(f"The deafult language is Python!!")

# class Developer(Programmer):
#     def showFramework(self):
#         print("Working with Django!!")


# emp1 = Employee(420, "Rohan Das")
# emp1.showDetails()
# emp2 = Programmer(421, "Farhan Pasha")
# emp2.showLanguage()
# emp2.showDetails()
# emp3 = Developer(421, "Rahul Singh")
# emp3.showFramework()
# emp3.showLanguage()
# emp3.showDetails()

# class Student:
#     def __init__(self):
#         self.__name = "Farhan"

# a = Student()

# print(a.__name) #Cannot be accessed directly

# print(a._Student__name)

# print(a.__dir__())

# Single Inheritance

# class Animal:
#     def __init__(self, name, species):
#         self.name = name
#         self.species = species

#     def make_sound(self):
#         print("Sound made by the animal")

# class Dog(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self, name, species="Dog")
#         self.breed = breed
#     def make_sound(self):
#         print("Bark!!")

# d = Dog("Dog", "German Dog")
# d.make_sound()

# ani = Animal("Dog", "Dog")
# ani.make_sound()


# Multiple Inheritance

# class Employee:
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(f"The name is {self.name}")

# class Dancer:
#     def __init__(self, dance):
#         self.dance = dance

#     def show(self):
#         print(f"The dance is {self.dance}")

# class  DancerEmployee(Employee, Dancer):
#     def __init__(self, dance, name):
#         self.dance = dance
#         self.name = name

# # class  DancerEmployee(Dancer, Employee):
# #     def __init__(self, dance, name):
# #         self.dance = dance
# #         self.name = name

# de = DancerEmployee("Kathak", "Shivani")
# print(de.name, de.dance)

# de.show() # First class method will call (Employee, Dancer) so Employee show method will call here.

# print(DancerEmployee.mro())


# Multilevel Inheritance

# class Animal:
#     def __init__(self, name, species):
#         self.name = name
#         self.species = species

#     def show_details(self):
#         print(f"Name: {self.name}")
#         print(f"Species: {self.species}")

# class Dog(Animal):
#     def __init__(self, name, breed):
#         Animal.__init__(self, name, species="Dog")
#         self.breed = breed

#     def show_details(self):
#         Animal.show_details(self)
#         print(f"Breed: {self.breed}")

# class GoldenRetriever(Dog):
#     def __init__(self, name, color):
#         Dog.__init__(self, name, breed="Golden Retriever")
#         self.color = color

#     def show_details(self):
#         Dog.show_details(self)
#         print(f"Color: {self.color}")

# obj = GoldenRetriever("Tommy", "Black")
# obj.show_details()

# dog = Dog("Tommy2" , "White")
# dog.show_details()

# print(GoldenRetriever.mro())


# Hybrid Inheritance
class BaseClass:
    pass

class Derived1(BaseClass):
    pass

class Derived2(BaseClass):
    pass

class Derived3(Derived1, Derived2):
    pass


# class Device:
#     def __init__(self, brand):
#         self.brand = brand

#     def power_on(self):
#         return f"{self.brand} device is now ON."

# class Phone(Device):
#     def make_call(self, number):
#         return f"Calling {number}..."

# class Camera(Device):
#     def take_photo(self):
#         return "Photo captured successfully!"

# # Smartphone combines Phone and Camera (Multiple Inheritance)
# # Phone and Camera both stem from Device (Hierarchical Inheritance)
# class Smartphone(Phone, Camera):
#     def __init__(self, brand, model):
#         # Passes initialization up the MRO chain safely
#         super().__init__(brand)  
#         self.model = model

#     def get_details(self):
#         return f"{self.brand} {self.model}"

# # --- Execution ---
# my_phone = Smartphone("Apple", "iPhone 15")

# # Accessing methods from all levels of the hybrid chain
# print(my_phone.power_on())   # From Device -> "Apple device is now ON."
# print(my_phone.make_call("999-000"))  # From Phone -> "Calling 999-000..."
# print(my_phone.take_photo())  # From Camera -> "Photo captured successfully!"


# Hierarchical Inheritance

# Hierarchical inheritance is an object-oriented programming pattern where multiple subclasses
# inherit from a single base class. It allows you to share common attributes and methods in
# one root class while creating distinct variations in the child classes.

# Base Class (Parent)
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        return f"The engine of the {self.brand} {self.model} is now running."

# Subclass 1 (Child)
class Car(Vehicle):
    def open_trunk(self):
        return "Trunk opened. Ready for luggage!"

# Subclass 2 (Child)
class Bike(Vehicle):
    def kickstand_up(self):
        return "Kickstand raised. Ready to ride!"

# Subclass 3 (Child)
class Truck(Vehicle):
    def load_cargo(self, weight):
        return f"Loaded {weight} tons of cargo into the bed."


# --- Execution ---

# 1. Create a Car instance
my_car = Car("Tesla", "Model 3")
print(my_car.start_engine())  # Shared method -> "The engine of the Tesla Model 3 is now running."
print(my_car.open_trunk())    # Unique method -> "Trunk opened. Ready for luggage!"

# 2. Create a Bike instance
my_bike = Bike("Yamaha", "R1")
print(my_bike.start_engine()) # Shared method -> "The engine of the Yamaha R1 is now running."
print(my_bike.kickstand_up()) # Unique method -> "Kickstand raised. Ready to ride!"

# 3. Create a Truck instance
my_truck = Truck("Ford", "F-150")
print(my_truck.start_engine()) # Shared method -> "The engine of the Ford F-150 is now running."
print(my_truck.load_cargo(2))  # Unique method -> "Loaded 2 tons of cargo into the bed."



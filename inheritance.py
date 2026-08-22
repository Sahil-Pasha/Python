class Employee:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def showDetails(self):
        print(f"The name of the Employee: {self.name} with id: {self.id}")


class Programmer(Employee):
    def showLanguage(self):
        print(f"The deafult language is Python!!")

class Developer(Programmer):
    def showFramework(self):
        print("Working with Django!!")


emp1 = Employee(420, "Rohan Das")
emp1.showDetails()
emp2 = Programmer(421, "Farhan Pasha")
emp2.showLanguage()
emp2.showDetails()
emp3 = Developer(421, "Rahul Singh")
emp3.showFramework()
emp3.showLanguage()
emp3.showDetails()

class Student:
    def __init__(self):
        self.__name = "Farhan"

a = Student()

# print(a.__name) #Cannot be accessed directly

print(a._Student__name)

print(a.__dir__())



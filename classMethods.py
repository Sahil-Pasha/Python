# class Employee:
#     company = "Apple"

#     def show(self):
#         print(f"The name of the {self.name} and company is {self.company}")

#     @classmethod # If i am adding the class decorator, It will take first argument as class.
#     def changeCompany(cls, newCompany):
#         cls.company = newCompany

# e1 = Employee()
# e1.name = "Farhan"
# e1.show()
# e1.changeCompany("Tesla")
# e1.show()
# print(Employee.company)

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # We can use class method as an Alternative Constructor
    @classmethod
    def fromStr(cls, string):
        return cls(string.split("-")[0], string.split("-")[1])


e1 = Employee("Farhan", 1500)
print(e1.name)
print(e1.salary)

string = "John-1200"
e2 = Employee.fromStr(string)
print(e2.name)
print(e2.salary)
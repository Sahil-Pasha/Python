class ParentClass:
    def parent_method(self):
        print("This is the parent method from parent class")

class ChildClass(ParentClass):
    def parent_method(self):
        print("Farhan")
        super().parent_method()

    def child_method(self):
        print("This is the Child method")
        super().parent_method()

child_object = ChildClass()
child_object.child_method()
child_object.parent_method()

print("=============== Example 2 ==============")

class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

class Programmer(Employee):
    def __init__(self, name, id, lang):
        super().__init__(name, id)
        self.lang = lang

emp = Employee("Harry", 240)
prog = Programmer("Farhan", 567, "Python")

print(emp.name)
print(emp.id)

print(prog.name)
print(prog.id)
print(prog.lang)



    
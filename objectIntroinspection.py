x = [1,2,3]
print(dir(x))

print(x.__add__)

y = (1,2,3)
print(dir(y))

print(y.__add__)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p = Person("John", 50)
print(p.__dict__)

print(help(str))

print(help(Person))
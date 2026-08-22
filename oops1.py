class Person:
    name = "Farhan"
    occupation ="Software Engineer"
    netWorth = 10
    def info(self):
        print(f"{self.name} is a {self.occupation}")

# self is current reference variable

# Creation of an object
a = Person()

print(a.name)
a.info()

a.name = "Rehan"
a.occupation = "Businessman"
print(f"{a.name} Bhai is {a.occupation} hain")

b = Person()
b.name = "Adnan"
b.occupation = "Nurse"
b.info()
class Person:
    def __init__(self, n, o):
        print("Hey, My name is Farhan")
        self.name = n
        self.occ = o

    def info(self):
        print(f"{self.name} is a {self.occ}")

a = Person("Rehan", "Businessman")
b = Person("Adnan", "Nurse")
a.info()
b.info()

# In Python, the primary difference is scope: instance variables belong to a specific object,
# while class variables are shared by all instances of that class.


# Feature           Instance Variable                                         Class Variable
# Ownership         Owned by a specific instance (object).                    Owned by the class itself.
# Memory            Allocated separately for every single object.             Only one copy exists in memory, shared by all.
# Where Defined     Inside methods (usually inside __init__) using self.      Inside the class construction, but outside any methods.
# Access via        instance.variable                                         Class.variable or instance.variable

class Library:
    # CLASS VARIABLE: Shared by all libraries
    organization_name = "City Central Library Network"

    def __init__(self, branch_name, books):
        # INSTANCE VARIABLES: Unique to each library object
        self.branch_name = branch_name
        self.books = books

# Create two distinct library objects
branch_A = Library("Downtown Branch", ["Maths", "Physics"])
branch_B = Library("Uptown Branch", ["History", "Art"])

# 1. Modifying an instance variable affects ONLY that object
branch_A.books.append("Chemistry")
print(branch_A.books)  # Output: ['Maths', 'Physics', 'Chemistry']
print(branch_B.books)  # Output: ['History', 'Art'] (Unchanged!)

# 2. Accessing the class variable from instances or the class
print(branch_A.organization_name) # Output: City Central Library Network
print(Library.organization_name)  # Output: City Central Library Network

# 3. Modifying the class variable affects ALL instances globally
Library.organization_name = "Global Library Network"
print(branch_A.organization_name) # Output: Global Library Network
print(branch_B.organization_name) # Output: Global Library Network


class Employee:
    companyName = "GlobalLogic" # Class variable
    def __init__(self, name):
        self.name = name # Instance Variable
        self.raise_amount = 5000 # Instance Variable

    def showDetails(self):
        print(f"The name of the Employee is {self.name} and raise amount is {self.raise_amount} in {self.companyName} Company.")

# Employee.showDetails(emp1)
emp1 = Employee("Farhan")
emp1.raise_amount = 70000
emp1.companyName = "GL India"
emp1.showDetails()
Employee.companyName ="Google"
print(Employee.companyName)


emp2 = Employee("Rehan")
emp2.companyName = "Apple"
emp2.showDetails()




x = 4
print(x)

def hello():
    x = 5
    print(f"The local x is {x}")
    print("Hello, Farhan")

print(f"The global x is {x}")
hello()
print(f"The global x is {x}")


l = 10 # global variable

def my_function():
    m = 5 #local variable
    print(m)

my_function()
print(l)
#print(m) # this will cause an error because m is local variable and it is not accessible outside of the function.


# We can override the global variable inside the function using global keyword
p = 4

def your_function():
    global p # This is not recommended
    p = 10
    q = 8
    print(q)

your_function()
print(p)

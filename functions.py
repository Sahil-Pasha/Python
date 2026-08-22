def calculateGmean(a, b):
    mean = (a*b)/(a+b)
    print(mean)

calculateGmean(5, 10)

def isGreater(a,b):
    if a> b:
        print(a, "is greater than", b)
    else:
        print(b, "is greater than", a)

isGreater(15, 10)

def isLesser(a,b):
    pass



def avearege(a,b):
    mean = (a+b)/2
    print(mean)

avearege(5, 10)

#Arguments type

#default arguments
def sum(a=10, b =16):
    print(a+b)
sum()
sum(2, 5)
sum(3)

# keyword arguments
sum(b=5, a=10)

# Required arguments
def multiply(a, b=3):
    return a*b

mul = multiply(5)
result = multiply(5, 10)
print(mul)
print(result)

# variable length arguments
def sumAll(*args):
    print(type(args))
    total = 0
    for i in args:
        total += i
    print(total)

sumAll(1, 2, 3, 4, 5)

def  name(**name):
    print(type(name))
    print("hello,", name["fname"], name["mname"], name["lname"])

name(fname="John", mname="Ferry", lname="Kennedy")


   
def double(x):
    return x*2
print(double(5))

triple = lambda x : x*3
print(triple(5))

avg = lambda x, y, z: (x+y+z)/3
print(avg(2,4,6))

# We can pass function inside the function
def appl(fn, value):
    return 6 + fn(value)

print(appl(triple, 4))

print(appl(lambda x : x*6, 3))

productOfTwoNumbers = lambda x, y: print(f'{x} * {y} = {x * y}')
productOfTwoNumbers(18, 6789)

l = [2,5,8,3,5,8,4]

def cube(x):
    return x*x*x

# MAP
newl = list(map(cube, l))
print(newl)

newl1 = list(map(lambda x : x *x, l))
print(newl1)

#FILTER -> filter(predicate, iterable)

def filter_function(a):
    return a > 4
newl2 = list(filter(filter_function, l))
print(newl2)

newl3 = list(filter(lambda a : a > 5, l))
print(newl3)

#REDUCE -> reduce(function, iterable)
from functools import reduce
numbers = [1,2,3,4,5,6,7,8,9]

def mySum(x, y):
    return x+y

sum = reduce(mySum, numbers)
print(sum)

sum2 = reduce(lambda x, y : x + y, numbers)
print(sum2)


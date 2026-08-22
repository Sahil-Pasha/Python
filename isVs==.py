# is comparing the exact location of object in memory.

# == compares the value (Content).

a = "hello"
b = "hello"

print(a == b)
print(a is b)

c = 5
d = 5

print(a == b)
print(a is b)



e = 4
f = "4"

print(e == f)
print(e is f)

list1 = [1, 2, 56]
list2 = [1, 2, 56]

print(list1 == list2) # Compares value
print(list1 is list2) # Compares memory Location


tup1 = (1,3,5)
tup2 = (1,3,5)
print(tup1 == tup2)
print(tup1 is tup2)
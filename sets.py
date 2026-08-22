# Set is unordered collection of objects
# It is ummutable
# Do not contains duplicates
s = {2, 9,8,8,8,4, 2, 4, 5,5,6,6,7,3,4,3,5,2}
print(s)

info = {"Farhan", 19, False, 5.14, 19}
print(info)

# how to create the empty set
haryy = {}
farhan = set()
print(type(farhan))
print(type(haryy))

for value in info:
    print(value)

# Operations on set

s1 = {1,2,3,4,7}
s2 = {7,8,9}

print(s1.union(s2))

s3 ={10, 19, 21, 24}
s4 ={24, 26, 28, 29}

s3.update(s4)
print(s3, s4)

s4.update(s3)
print(s4, s3)


cities1 = {"USA", "UK", "India", "Pak","Japan", "Ban", "China"}
cities2 = {"China", "Ireland", "Aus", "Ban", "Bhutan", "India"}

cities3 = cities1.intersection(cities2)
print(cities3)

cities1.intersection_update(cities2)
print(cities1, cities2)

cities2.intersection_update(cities1)
print(cities2, cities1)

cities4 = cities1.union(cities2)
print("Union: ", cities4)
cities5 = cities1.intersection(cities2)
print("Intersaction: ", cities5)

cities6 = cities1.symmetric_difference(cities2)
print("Symmetric difference", cities6)




  





dict = {
    "Harry":"Human being",
    "Spoon":"Object"
}
print(dict)

# Python 3.7 onwards dictionaries are ordered before that they are unordered
dict1 = {
    23:"Farhan",
    24:"Rehan",
    25:"Adnan",
    26:"Arman"
}
print(dict1[24])

print(dict1)
print(dict1[25])
print(dict1.get(23))

#print(dict1[30]) #It will return an error
print(dict1.get(30)) # It will retrun none

print(dict1.keys())
print(dict1.values())

for key in dict1.keys():
    print(dict1[key])


print(dict1.items())

for key, value in dict1.items():
    print(f"The value for key {key} is {value}")


emp1 = {122: 45, 123:56, 124 :45, 125:89}
emp2 = {222:78, 223:78, 224:89}

# emp1.update(emp2)

# print(emp1)

# emp1.clear()
# print(emp1)

# emp1.pop(124)
# print(emp1)

# emp1.popitem()
# print(emp1)

# del emp1 // It will delete the whole dictionary

del emp1[122]
print(emp1)








tup = (1, 2, 3)
print(type(tup))
print(tup)
print(len(tup))

# Compile will comfues here
tup1 = (1) 
print(type(tup1))

#We have to use comma to make it a tuple
tup2 = (1,)
print(type(tup2))

tup3 = (1, 2, 3, 4, 5, "farhan", 3.14, True)
print(tup3)

print(tup3[0])
print(tup3[1])
print(tup3[2])
print(tup3[-1])

# manipulation of tuples

countries = ("Pakistan", "India", "China", "USA", "UK")
print(countries)
temp = list(countries)
temp.append("Canada") #adding new element to the list
temp.pop(3) #removing an element from the list
temp[2] = "Japan" #changing an element in the list
countries = tuple(temp)
print(countries)


contries2 = ("Bangladesh", "Somalia", "RSA", "Mexico")

countries3 = contries2 + countries #Concatenation of tuples
print(countries3)

tup3 = (1, 2, 3, 4, 5, 2,2,23,2)
res = tup3.count(2)
print(res)

# First occurence of the element
res1 = tup3.index(2) 
print(res1)

# it will find the 2 in from index 3 to index 6
res2 = tup3.index(2, 3, 6)
print(res2)






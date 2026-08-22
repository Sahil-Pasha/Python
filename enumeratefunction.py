marks = [12, 45, 76, 89, 29, 38, 49]

# without enumerator
index = 0
for mark in marks:
    print(mark)
    if(index == 3):
        print("Farhan is awesome!!")
    index += 1

# With Enumerator (It will use list, tuple or String)
for index, mark in enumerate(marks): # always (index, value) -> index is always go with the first variable
    print(mark)
    if(index == 3):
       print("Farhan is awesome with Enumerate function!!")

for value in enumerate(marks):
    print(value)

for index, mark in enumerate(marks, start=1): # we can give the initial value of the index like index will start at 2 in this case
    print(mark)
    if(index == 3):
       print("Farhan is awesome with  start Enumerate function!!")



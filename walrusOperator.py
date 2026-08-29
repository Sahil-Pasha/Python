# New to python 3.8

a = True
print(a:=False)



numbers = [1,2,3,4,5]
while( n:= len(numbers)) > 0:
    print(numbers.pop())

# Y thi Aam Zindagi

# foods = list() # To create the Empty List

# while True:
#     food = input("Enter your favourite food: ")
#     if food == "quit":
#         break
#     foods.append(food)
# print(foods)

# Now Walrus Zindagi
foods = list()
while(food := input("Enter your favourite food: ")) != "quit":
    foods.append(food)
print(foods)


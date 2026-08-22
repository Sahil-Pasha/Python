# print("Hello, World! Welcome to Python programming.")

# email = input("Please enter your email address: ")
# password = input("Please enter your password: ")

# print("You have entered the following credentials:")
# print(f"Email: {email}")
# print(f"Password: {password}")


# While Loop
# number = int(input("Please enter a number: "))
# i = 1

# while i <= 11:
#     result = number * i
#     print(f"{number} x {i} = {result}")
#     i += 1


# Guess the Jackpot Number Game
# import random
# jackpot = random.randint(1, 100)

# gusess = int(input("Guess the jackpot number: "))
# counter = 1

# while gusess != jackpot:
#     if gusess < jackpot:
#         print("Too low! Try again.")
#     else:
#         print("Too high! Try again.")
    
#     gusess = int(input("Guess the jackpot number: "))
#     counter += 1

# print("Congratulations! You guessed the jackpot number.")
# print(f"It took you {counter} attempts.")

#  for loops

from sys import modules


res = list(range(1, 11))
# print(res)

odd_numbers = list(range(1, 11, 2))  # This will generate a list of odd numbers from 1 to 10
# print(odd_numbers)

# for i in range(1, 11):
    # print(i)
# for i in "Kolkat":
    # print(i)

# rows = int(input("Enter the number of rows: ")) 
# for i in range(1, rows+1):
#     for j in range(0, i):
#         print("*", end=" ")
#     print("")


# for i in range(1, 6):
#     if i == 5:
#         break
#     print(i)

# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(i)
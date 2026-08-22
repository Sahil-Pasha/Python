# a = input("Enter the number: ")

# print(f"Multiplication table of {a} is: ")

# try:
#     for i in range(1,11):
#         print(f"{int(a)} X {i} = {int(a)*i}")
# except Exception as e:
#     print("Invalid input")

# print("Some imp code will come here")

# try:
#     num = int(input("Enter an integer: "))
# except ValueError:
#     print("Number Entered is not an integer")
# except IndexError:
#     print("Index Error")


# try:
#     num = int(input("Enter an integer: "))
#     a = [6, 3]
#     print(a[num])
# except ValueError:
#     print("Number Entered is not an integer")
# except IndexError:
#     print("Index Error")

# finally block
# try:
#     l = [1,4,7,8]
#     i = int(input("Enter the index: "))
#     print(l[i])
# except:
#     print("Some error occurred")
# finally:
#     print("This will always executed")

#Custom error -> we use raise keyword to handle the custom error
a = input("Enter any value between 5 and 9: ")
b = a.lower()

if(b == 'quit'):
    print("Quite will run here..")
else:
    a = int(b)
    if (a < 5 or a > 9): 
        raise ValueError("Value should be between 5 and 9")



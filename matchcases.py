x = int(input("Enter the number: "))

match x:
    case 0:
        print("x is zero")
    case 1:
        print("X is one")
    case 5:
        print("X is five")
    case _:
        print("X is not zero, one or five")

y = int(input("Enter the number: "))

match y:
    case 0:
        print("y is zero")
    case 1:
        print("y is one")
    case 5:
        print("y is five")
    case _ if(y != 90):
        print(y, "is not zero, one or five and also not 90")
    case _ if(y != 80):
        print(y, "is not zero, one or five and also not 80")
    case _:
        print(y, "is not zero, one or five and also not 90 or 80")
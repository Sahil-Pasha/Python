import random
user = int(input("Enter 0 for Snakes, 1 for Water, and 2 for Gun: "))
comp = random.randint(0,2)

def check(comp, user):
    if comp == user:
        return 0

    if(comp == 0 and user == 1):
        return -1
    if(comp == 1 and user == 2):
        return -1
    if(comp == 2 and user == 0):
        return -1
    
    return 1

score = check(comp, user)

print("You Choose: ", user)
print("Comp Choose: ", comp)
if score == 0:
    print("It's a draw!!")
elif score == -1:
    print("You Lose!!")
else:
    print("You won!!")



 
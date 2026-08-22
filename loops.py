
# For loop in python

# name = "farhan"

# for i in name:
#     print(i, end=",")
#     if(i == "h"):
#         print("This is h")

# colors = ["red", "green", "blue", "yellow"]

# for y in colors:
#     print(y, end="-")
#     if(y =="blue"):
#         print("Blue is my favourite color")

#0 to 4
# for k in range(5):
#     print(k)

#5 include and 10 exclude
# for l in range(5, 10): 
#     print(l)

#5 include and 10 exclude and 2 is step
# for m in range(5, 12, 2): 
#     print(m)

# while loop in python

i = 0
while(i < 5):
    print(i, end=",")
    i += 1

for i in range(5):
    print(i)
else:
    print("Sorry there is no i")

for i in []:
    print(i)
else:
    print("I hai hi nhi to mai kaise run krun")


# for i in range(6):
#     print(i)
#     if i == 4:
#         break
# else:
#     print("I ka kya hua")
print("==========")
index = 0
while index < 7:
    print(index)
    index = index + 1
    if index == 4:
        break
else:
    print("Index will not come here")

index1 = 0
while index1 < 7:
    print(index1)
    index1 = index1 + 1
    # if index1 == 4:
    #     break
else:
    print("Index will come here")

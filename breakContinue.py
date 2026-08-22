# break == Loop ko chod kr nikal jao
for i in range(12):
    if i == 10:
        break
    print("5 X", i+1, "=", 5*(i+1))

print("Mai loop se nikal aaaya")

#continue == Iteration ko chodkar nikal jao

for i in range(12):
    if i == 10:
        print("Skip the iteration")
        continue
    print("5 X", i+1, "=", 5*(i+1))



 
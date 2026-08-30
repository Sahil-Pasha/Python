def my_generator():
    for i in range(10):
        yield i

gen = my_generator()
print(next(gen)) # output: 0
print(next(gen)) # output: 1
print(next(gen)) # output: 2
print(next(gen)) # output: 3


for j in gen:
    print(j)


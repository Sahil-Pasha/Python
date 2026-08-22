def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * factorial(n-1)

# print(factorial(6))
# print(factorial(5))
# print(factorial(4))
# print(factorial(3))


# f0 = 0
# f1 = 1

# f2 = f0 + f1
# f(n) = f(n-1) + f(n-2)

def fibonacci(n):
    if(n==0):
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(8))
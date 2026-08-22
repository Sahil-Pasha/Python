def square(n):
    '''Takes in a number n, returns the square of n'''
    print(n*n)

square(5)

# docstring always comes after the function name

def cube(n):
    '''Takes in a number n, returns the cube of n'''
    print(n*n*n)

cube(5)
print(cube.__doc__)

# This is not doc string
def mul2(n):
    print(2*n)
    '''Takes in a number n, returns the cube of n'''

mul2(5)
print(mul2.__doc__)


#PEP8 -> Python Enhancement Proposal

def greet(fx):
    def mfx():
        print("Good Morning!!")
        fx()
        print("Thanks for Using the Function!!")
    return mfx

@greet
def hello():
    print("Hello, Farhan!!")

greet(hello()) # We can directly call this if we do not want to use @greet 

hello()

# *args = It will take all arguments as tuple

# **kwargs = It will take all arguments as Dictionary

def greet1(fx):
    def mfx(*args, **kwargs):
        print("Good Moring again!!")
        fx(*args, **kwargs)
        print("Thanks agian!!")
    return mfx

@greet1
def add(a, b):
    print(a+b)

add(1,2)

greet1(add(1,2))

import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def log_function_call(func):
    def decorated(*args, **kwargs):
        logging.info(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"{func.__name__} returned {result}")
        return result
    return decorated

@log_function_call
def my_function(a, b):
    return a + b

my_function(3,5)



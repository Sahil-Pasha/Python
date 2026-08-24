def add(a, b):
    return a + b

class Math:
    def __init__(self, num):
        self.num = num

    def addToNum(self, n):
        self.num = self.num + n

    @staticmethod
    def add(a, b):
        return a + b

a = Math(5)
a.addToNum(10)
print("Non static method sum is: ", a.num)

# static method call
staticRes = Math.add(6, 8)
print("Static method sum is: " , staticRes)

# static method call method is on global space
print("Static method outside class sum is: ", add(7, 9))
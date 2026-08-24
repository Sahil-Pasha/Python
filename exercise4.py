message = input("Enter your message: ")

def code(msg):
    if len(msg) >= 3:
        res = msg[1:] + msg[0]
        threeIniChar = input('Enter three random character: ')
        threeLastChar = input('Enter three random character: ')
        res = threeIniChar + res + threeLastChar
    else:
        res = msg[::-1]

    return res

codedMessage = code(message)
print("CodedMessage" ,codedMessage)

def decode(msg):
    if len(msg) < 3:
        res = msg[::-1]
    else:
        res = msg[len(msg)-4] + msg[3:len(msg)-4]

    return res

decodedMessage = decode(codedMessage)
print("DeCodedMessage",decodedMessage)






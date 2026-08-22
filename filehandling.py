# Reading a file
# f = open('myfile.txt', 'r')
# print(f)

# text = f.read()
# print(text)
# f.close()

# Writing in a file
# f = open('myfile.txt', 'w')
# f.write("and I am also good human")
# f.close()

# appending some thing in a file
# f = open('myfile.txt', 'a')
# f.write("and I am also good human")
# f.close()

# with keyword we do not have to close the file
# with open('myfile.txt', 'a'):
#     f.write("and I am also good human")
 
# readlineline
# f = open('myfile.txt', 'r')
# while True:
#     line = f.readline()
#     print(line)
#     if not line:
#         break

# f = open('myfile.txt', 'r')
# i = 0
# while True:
#     i = i + 1
#     line = f.readline()
#     if not line:
#         break
#     m1 = int(line.split(",")[0])
#     m2 = int(line.split(",")[1])
#     m3 = int(line.split(",")[2])
#     print(f"Marks of student {i} in Maths is: {m1}")
#     print(f"Marks of student {i} in English is: {m2}")
#     print(f"Marks of student {i} in Science is: {m3}")
#     print(line)


# f = open("myfile2.txt", 'w')
# lines = ['line 1\n', 'line 2\n', 'line 3\n']
# f.writelines(lines)
# f.close()

# with open('myfile.txt', 'r') as f:
#     print(type(f))
#     # Move to the 10th byte in the file
#     f.seek(10)

#     # Tell us the seek number
#     print(f.tell())
#     #Read the next 5 bytes
#     data = f.read(5)
#     print(data)


with open('sample.txt', 'w')as f:
    f.write("Farhan pasha")
    # It will allow us to write only 5 byte
    f.truncate(6)

with open('sample.txt', 'r') as f:
    print(f.read())




# import time

# timestamp = time.strftime('%H:%M:%S')
# print(timestamp)
# timestamp = time.strftime('%H')
# print(timestamp)
# timestamp = time.strftime('%M')
# print(timestamp)
# timestamp = time.strftime('%S')
# print(timestamp)

# current_time_hr = int(input("Enter the current time in hours (0-23): "))
# current_time_min = int(input("Enter the current time in minutes (0-59): "))
# current_time_sec = int(input("Enter the current time in seconds (0-59): "))

# print("Current time is: {:02d}:{:02d}:{:02d}".format(current_time_hr, current_time_min, current_time_sec))

# if(current_time_hr >= 5 and current_time_hr < 12):
#     print("Good Morning!")
# elif(current_time_hr >= 12 and current_time_hr < 17):
#     print("Good Afternoon!")
# else:
#     print("Good Evening!")

# Short hand of if else
a = 331
b = 332

print("A is greater than B") if a > b else print("A is equat to B") if a==b else print("B is greater than A")

c = 9 if a > b else 0
print(c)
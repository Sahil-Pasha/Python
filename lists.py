colors = ["red", "blue", "green", "yellow", "purple"]
print(colors)
print(type(colors))

print(colors[0])
print(colors[1])
print(colors[2])
print(colors[3])
print(colors[4])
print(colors[-1])
print(colors[-2])

print(len(colors))


if "blue" in colors:
    print("Blue is in the list.")
else:
    print("Blue is not in the list.")

#list comprehension

lst1 = [i for i in range(10)]
print(lst1)

lst2 = [i*i for i in range(10)]
print(lst2)

lst3 = [i*i for i in range(10) if i%2 == 0]
print(lst3)

lst4 = [11, 34, 56, 23, 87, 24, 45, 67, 24, 89, 90, 24]
lst4.append(100)
print(lst4) 
lst4.sort()
print(lst4)

lst4.sort(reverse=True)
print(lst4) 

lst4.reverse()
print(lst4)

print(lst4.index(56))

print(lst4.count(24))

m = lst4.copy()
m.append(200)
print(m)

print(lst4)

m.insert(2, 300)
print(m)

lst5 = [900, 10000, 20000]

lst5.extend(m)
print(lst5)

lst6 = [1, 2, 3]
lst7 = [4, 5, 6]
lst8 = lst6 + lst7
print(lst6)
print(lst7)
print(lst8)






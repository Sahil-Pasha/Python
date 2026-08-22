#before
name = "farhan"
country ="india"

letter = "Hey, My name is {} and i am from {}"
print(letter.format(name, country))

print(letter.format(country, name))

letter2 = "Hey, My name is {1} and i am from {0}"


print(letter2.format(country, name))

txt = "For only {price:.2f} dollars!!"
print(txt.format(price = 78.90876789))


#After
name2 = "Amir"
country2 = "USA"
print(f"hey, My name is {name2} and I am from {country2}")


price = 78.3456789
txt1 = f"For only {price:.2f} dollars!!"
print(txt1)

print(f"{2*30}")
print(type(f"{2*30}"))

print(f"Hey, My name is {{name}} and I am from {{country}}")




import re

pattern = r"[A-Z]+yclone"

text = '''This is good to have cyclone but dyclone is also
having issues with the cyclone but dyclone do not any problem
with cyclone so cyclone should be understand this'''

# match = re.search(pattern, text)
# print(match)


matches = re.finditer(pattern, text)

for match in matches:
    print(match.span())
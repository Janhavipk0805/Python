import re

text = "PyThon Java C++"

result = re.findall(r'[A-Z]', text)

print(result)
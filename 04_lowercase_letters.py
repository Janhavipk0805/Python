import re

text = "PyThon Java"

result = re.findall(r'[a-z]', text)

print(result)
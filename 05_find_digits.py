import re

text = "Python123 Java456"

result = re.findall(r'[0-9]', text)

print(result)
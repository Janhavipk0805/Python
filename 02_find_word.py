import re

text = "Python is easy and Python is powerful"

result = re.findall("Python", text)

print(result)
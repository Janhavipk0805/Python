import re

text = "I like Python and Java"

result = re.findall(r'Python|Java', text)

print(result)
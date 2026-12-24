import re

text = "a aa aaa aaaa"

result = re.findall(r'a*', text)

print(result)
import re

text = "My numbers are 9876543210 and 9123456789"

result = re.findall(r'\d+', text)

print(result)
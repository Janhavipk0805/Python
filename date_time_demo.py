a = int(input("Enter a number:"))
b = int(input("Enter a number:"))

greater = lambda a,b: a if a >b else b

print("Greater number:",greater(a,b))
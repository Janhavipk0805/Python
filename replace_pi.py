def replacePi(s: str) -> str:

    s = s.replace("pi", "3.14")

    return s


s = input("Enter a string: ")

print("Updated String:", replacePi(s))
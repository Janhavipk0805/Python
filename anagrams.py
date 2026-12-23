def anagram(n1: int, n2: int) -> bool:
    if sorted(str(n1)) == sorted(str(n2)):
        return True
    else:
        return False


n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

print(anagram(n1, n2))
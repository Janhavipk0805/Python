
def isPalindrome(s):
    s = s.lower()

    if s == s[::-1]:
        return True

    return False


# Main program
s = "madam"

result = isPalindrome(s)

print("Output:", result)

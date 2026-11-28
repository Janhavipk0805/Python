class Calculator:
    def square(self,n):
      sq = n * n
      return sq

c1 = Calculator()
answer = c1.square(2)
print("Square:",answer)
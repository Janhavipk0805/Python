class Calculator:
    def multiply(self,a,b):
        self.a = a
        self.b = b
        mul = self.a * self.b
        return mul
A = int(input("Enter a number:"))
B = int(input("Enter a number:"))
c1 = Calculator()
mult=c1.multiply(A,B)
print("Multiplication:",mult)
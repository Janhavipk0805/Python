class Temperature:
    def __init__(self):
        self.__celsius = 0
    @property
    def celsius(self):
        return self.__celsius
    @celsius.setter
    def celsius(self,temp):
        if temp >= -273.15:
            self.__celsius = temp
        else:
            print("Invalid input")
temp = float(input("Enter temperature:"))
t1 = Temperature()
t1.celsius = temp
print("Temperature:",t1.celsius)
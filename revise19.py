class Passenger:
    def __init__(self,name):
        self.name = name
class Bus:
    def __init__(self):
        self.passengers = []
    def add_passenger(self,p):
        self.passengers.append(p)
    def show(self):
        for p in self.passengers:
            print(p.name)
        
b1 = Bus()
p1 = input("Enter passenger:")
p2 = input("Enter passenger:")
p3 = input("Enter passenger:")

b1.add_passenger(Passenger(p1))
b1.add_passenger(Passenger(p2))
b1.add_passenger(Passenger(p3))

b1.show()
print("No. of passengers:",len(b1.passengers))

        
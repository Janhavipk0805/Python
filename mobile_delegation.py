class Battery:
    def power(self):
        print("Battery provides power")
class Mobile:
    def __init__(self):
        self.b = Battery()
    def start(self):
        self.b.power()
        print("Mobile started")
m = Mobile()
m.start()
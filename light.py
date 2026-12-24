class Light:
    def turn_off(self):
         print("Light is on")
class Laptop:
   def start(self):
      print("Laptop is starting")
   def shutdown(self):
      print("Laptop is shutting down")
li1 = Light()
li1.turn_off()
l1 = Laptop()
l2 = Laptop()
l1.start()
l1.shutdown()
l2.start()
l2.shutdown()
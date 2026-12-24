class Processor:
    def process(self):
        print("Processing data")
class Computer:
    def __init__(self):
        self.p = Processor()
    def run(self):
        self.p.process()
        print("Computer Running")
c1 = Computer()
c1.run()
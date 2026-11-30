class Printer:
    def print_doc(self):
        print("Printing document")
class Scanner:
    def __init__(self):
        self.p = Printer()
    def scan_doc(self):
        self.p.print_doc()
        print("Scanning document")
s1 = Scanner()
s1.scan_doc()    
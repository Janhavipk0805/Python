class Doctor:
    def check_patient(self):
        print("Doctor is checking patient")
class Hospital:
    def __init__(self):
        self.d = Doctor()
    def treatment(self):
        self.d.check_patient()
        print("Treatment started")
h1 = Hospital()
h1.treatment()
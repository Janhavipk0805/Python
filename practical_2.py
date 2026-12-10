
import threading

# Create Patient class
class Patient:

    # Constructor to initialize patient details
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    # Registration thread function
    def registration(self):
        print("\n--- Patient Registration ---")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    # Consultation thread function
    def consultation(self):
        print("\n--- Patient Consultation ---")
        print("Patient:", self.name)
        print("Consultation Status: In Progress")
        print("Consultation Completed Successfully!")


try:
    # Accept patient details
    pid = input("Enter Patient ID: ")

    # Check patient ID is numeric
    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric!")

    name = input("Enter Patient Name: ")

    # Check patient name is not empty
    if name.strip() == "":
        raise ValueError("Patient Name cannot be empty!")

    disease = input("Enter Disease Name: ")

    # Check disease name is not empty
    if disease.strip() == "":
        raise ValueError("Disease Name cannot be empty!")

    # Create Patient object
    p = Patient(pid, name, disease)

    # Create two threads
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    # Start both threads
    t1.start()
    t2.start()

    # Wait for both threads to finish
    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Error: Something went wrong!")

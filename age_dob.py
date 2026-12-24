from datetime import datetime

dob = datetime(2003, 5, 8)
today = datetime.now()

age = today.year - dob.year

if (today.month, today.day) < (dob.month, dob.day):
    age -= 1

print("Date of Birth:", dob.date())
print("Current Date:", today.date())
print("Age:", age, "years")
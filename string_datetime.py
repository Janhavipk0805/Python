from datetime import datetime

date_string = "15-12-2026"

date = datetime.strptime(date_string, "%d-%m-%Y")

print("Converted date:", date)
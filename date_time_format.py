from datetime import datetime

now = datetime.now()
print("Today:", now.strftime("%A, %d %B %Y"))
print("Time:", now.strftime("%I:%M %p"))
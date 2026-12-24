from datetime import datetime, timedelta

today = datetime.now()
tomorrow = today + timedelta(days=1)

print("Today:", today.date())
print("Tomorrow:", tomorrow.date())
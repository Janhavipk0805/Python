from datetime import datetime, timedelta

today = datetime.now()
future_date = today + timedelta(days=30)

print("Today:", today.date())
print("After 30 days:", future_date.date())
from datetime import datetime, timedelta

today = datetime.now()
yesterday = today - timedelta(days=1)

print("Today:", today.date())
print("Yesterday:", yesterday.date())
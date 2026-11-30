import datetime as d

print("Today's date:",d.date.today())
print("Current date and time:",d.datetime.now())
future_date = d.datetime.now() + d.timedelta(days = 30)
print("Date after 30 days:",future_date)
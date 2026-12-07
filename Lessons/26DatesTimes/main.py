from datetime import date as Date
from datetime import datetime as Datetime
from datetime import time as Time
from datetime import timedelta as Timedelta
from datetime import timezone as Timezone
from zoneinfo import ZoneInfo

# Date
date_time = Date(2024, 12, 2)
print(date_time)
current_time = Date.today()
print(current_time)
print(current_time.weekday())
print(current_time.isoweekday())
print(current_time.month)
fromDate = Date.fromtimestamp(1887639468)
print(fromDate)

print("====Time====")
# Time
time = Time(13, 12, 11)
time_iso = time.isoformat()
print(time)
print(time_iso)
print("hour =", time.hour)
print("minute =", time.minute)
print("second =", time.second)
print("microsecond =", time.microsecond)

print("====DateTime====")
# DateTime
yesterday = Datetime(2026, 12, 6, 6, 0, 0)
print(yesterday)
right_now = Datetime.now()
print(right_now)
print(right_now.month)
print(right_now.day)

yesterday_string = yesterday.isoformat(sep=" ")
print(yesterday_string)
formatted = yesterday.strftime("%d-%m-%Y %H:%M")
print(formatted)

yesterday_formatted = Datetime.strptime(yesterday_string, "%Y-%m-%d %H:%M:%S")

print("====TimeDelta====")
# TimeDelta
d1 = Date(2026, 12, 7)
# difference = Timedelta(days=11)
# destination = d1 + difference
destination = d1 + Timedelta(days=11)
print(destination)

d2 = Date(2026, 12, 18)
difference = d2 - d1
print(difference)
print(difference.total_seconds())
d3 = Datetime.now().replace(microsecond=0)
destination_hours = d3 + Timedelta(hours=4)
print(destination_hours)

print("====Timezone====")
# Timezone
ist = Timezone(Timedelta(hours=5, minutes=30, ), "IST")
dt = Datetime(2026, 12, 7, 9, 00, 00, tzinfo=ist)
print(dt)

timezone_now = Datetime.now(Timezone.utc)
print(timezone_now)
Baku = timezone_now.astimezone(ZoneInfo("Asia/Baku"))
print(Baku)
print(timezone_now.timestamp())

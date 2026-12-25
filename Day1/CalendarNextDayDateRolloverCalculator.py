day = 28
month = 2
year = 2024

# Check leap year rule
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if month == 2:
    max_days = 29 if is_leap else 28
elif month in (4, 6, 9, 11):
    max_days = 30
else:
    max_days = 31

day += 1
if day > max_days:
    day = 1
    month += 1
    if month > 12:
        month = 1
        year += 1

print(f"Next Date: {day:02d}-{month:02d}-{year}")
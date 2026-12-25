dep_hour = 22
dep_min = 45
duration = 195

total_mins = dep_hour * 60 + dep_min + duration
days_later = total_mins // 1440
rem_mins = total_mins % 1440

arr_hour = rem_mins // 60
arr_min = rem_mins % 60

print(f"Arrival Time: {arr_hour:02d}:{arr_min:02d} (+{days_later} day)")
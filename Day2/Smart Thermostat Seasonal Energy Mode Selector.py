season = 'S'
temp = 26

if season == 'S':
    season_name = "Summer"
    if temp > 28:
        mode = "High Cool"
        target_temp = 22
    elif temp >= 23:
        mode = "Eco Cool"
        target_temp = 25
    else:
        mode = "Fan Only"
        target_temp = temp
else:
    season_name = "Winter"
    if temp < 16:
        mode = "High Heat"
        target_temp = 22
    elif temp <= 22:
        mode = "Eco Heat"
        target_temp = 20
    else:
        mode = "Fan Only"
        target_temp = temp

print(f"Season: {season_name} | Temp: {temp} C -> Mode: {mode}")
print(f"Recommended Target Temp: {target_temp} C")
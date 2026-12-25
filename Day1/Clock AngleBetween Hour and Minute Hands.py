hour = 3
minute = 30

hour_angle = (hour % 12) * 30 + (minute * 0.5)
minute_angle = minute * 6

angle = abs(hour_angle - minute_angle)

# Always pick the smaller angle between the hands
if angle > 180:
    angle = 360 - angle

print(f"Smaller Hand Angle at {hour}:{minute:02d} -> {angle:.1f} degrees")
zone = 'E'
weight = 60
is_hazardous = True
is_priority = True

rates = {'N': 12, 'S': 15, 'E': 18, 'W': 14}

base_charge = weight * rates[zone]
heavy_fee = base_charge * 0.10 if weight > 50 else 0.0
hazard_fee = 500.0 if is_hazardous else 0.0

total = base_charge + heavy_fee + hazard_fee

if is_priority:
    total *= 1.25

print(f"Zone Base Charge  : Rs {base_charge:.2f}")
print(f"Heavy Fee (10%)   : Rs {heavy_fee:.2f}")
print(f"Hazard Escort Fee : Rs {hazard_fee:.2f}")
print(f"Priority Total    : Rs {total:.2f}")
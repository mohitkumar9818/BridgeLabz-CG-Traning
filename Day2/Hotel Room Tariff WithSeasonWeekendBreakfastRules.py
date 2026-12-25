room_type = 'D'
nights = 3
peak_season = True
weekend = True
breakfast = True

room_rates = {'S': 2500, 'D': 4000, 'U': 7000}

base_rate = room_rates[room_type]
if peak_season:
    base_rate *= 1.25  # 25% peak uplift on room base

extras = 0
if weekend:
    extras += 500
if breakfast:
    extras += 350

nightly_rate = base_rate + extras
total_bill = nightly_rate * nights

print(f"Nightly Rate : Rs {nightly_rate:.2f}")
print(f"{nights}-Night Total: Rs {total_bill:.2f}")
fragile = True
perishable = False
express = True
distance_km = 250

score = 0
if fragile:
    score += 40
if perishable:
    score += 50
if express:
    score += 30
if distance_km > 200:
    score += 20

if score >= 80:
    tier = "Tier-1 Urgent"
elif score >= 40:
    tier = "Tier-2 Fast"
else:
    tier = "Tier-3 Standard"

print(f"Priority Score: {score} | Tier: {tier}")
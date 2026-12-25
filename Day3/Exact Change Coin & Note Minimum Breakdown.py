paid = 2000
fare = 637
change = paid - fare

notes = [500, 200, 100, 50, 20, 10, 5, 2, 1]
breakdown = []

rem = change
for note in notes:
    count = rem // note
    if count > 0:
        breakdown.append(f"{note}x{count}")
        rem %= note

print(f"Change Owed: Rs {change}")
print(" | ".join(breakdown))
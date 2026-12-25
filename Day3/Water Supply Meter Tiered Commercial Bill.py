usage = 65

# Progressive slab calculation
if usage <= 20:
    bill = usage * 15
elif usage <= 50:
    bill = 20 * 15 + (usage - 20) * 28
else:
    bill = 20 * 15 + 30 * 28 + (usage - 50) * 42

if usage < 15:
    bill -= 100
    print(f"Usage Charge: Rs {bill:.2f} | Rebate Applied: Rs 100.00 | Total: Rs {bill:.2f}")
elif usage > 60:
    levy = bill * 0.12
    total = bill + levy
    print(f"Usage Charge: Rs {bill:.2f} | Levy (12%): Rs {levy:.2f} | Total: Rs {total:.2f}")
else:
    print(f"Usage Charge: Rs {bill:.2f} | Total: Rs {bill:.2f}")
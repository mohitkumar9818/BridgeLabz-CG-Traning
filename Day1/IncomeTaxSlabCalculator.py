income = 1400000.00
base_tax = 0.0

if income > 1200000:
    base_tax += (income - 1200000) * 0.15
    base_tax += 500000 * 0.10  # 7L to 12L slab
    base_tax += 400000 * 0.05  # 3L to 7L slab
elif income > 700000:
    base_tax += (income - 700000) * 0.10
    base_tax += 400000 * 0.05
elif income > 300000:
    base_tax += (income - 300000) * 0.05

cess = base_tax * 0.04
total_tax = base_tax + cess
net_pay = income - total_tax

print(f"Base Tax       : Rs {base_tax:.2f}")
print(f"Cess (4%)      : Rs {cess:.2f}")
print(f"Total Tax      : Rs {total_tax:.2f}")
print(f"Net Take-Home  : Rs {net_pay:.2f}")
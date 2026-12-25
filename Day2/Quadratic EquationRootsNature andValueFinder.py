import math

a = 1
b = -5
c = 6

disc = b * b - 4 * a * c

if disc > 0:
    root1 = (-b + math.sqrt(disc)) / (2 * a)
    root2 = (-b - math.sqrt(disc)) / (2 * a)
    print(f"Discriminant: {disc:.2f} | Nature: Two Real Roots")
    print(f"Root 1: {root1:.2f} | Root 2: {root2:.2f}")
elif disc == 0:
    root = -b / (2 * a)
    print(f"Discriminant: {disc:.2f} | Nature: One Repeated Real Root")
    print(f"Root: {root:.2f}")
else:
    print(f"Discriminant: {disc:.2f} | Nature: Complex (No Real Roots)")
plan = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

n = len(plan)

# Transpose in place first
for i in range(n):
    for j in range(i + 1, n):
        plan[i][j], plan[j][i] = plan[j][i], plan[i][j]

# Flip each row for 90-degree clockwise rotation
for row in plan:
    row.reverse()

print("Rotated 90 Clockwise:")
for row in plan:
    print(row)
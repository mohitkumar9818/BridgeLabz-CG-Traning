rows = 5
triangle = []

for r in range(rows):
    # Every row starts and ends with 1
    row = [1] * (r + 1)
    for c in range(1, r):
        row[c] = triangle[r - 1][c - 1] + triangle[r - 1][c]
    triangle.append(row)

for row in triangle:
    print(" ".join(str(x) for x in row))
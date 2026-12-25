grid = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]

rows = len(grid)
cols = len(grid[0])

zero_rows = set()
zero_cols = set()

# First pass: record original zero positions
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 0:
            zero_rows.add(r)
            zero_cols.add(c)

# Second pass: apply zeros without cascading
for r in range(rows):
    for c in range(cols):
        if r in zero_rows or c in zero_cols:
            grid[r][c] = 0

for row in grid:
    print(row)
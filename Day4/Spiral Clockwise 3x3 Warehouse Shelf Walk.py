grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

top, bottom = 0, len(grid) - 1
left, right = 0, len(grid[0]) - 1
spiral = []

while top <= bottom and left <= right:
    for c in range(left, right + 1):
        spiral.append(grid[top][c])
    top += 1

    for r in range(top, bottom + 1):
        spiral.append(grid[r][right])
    right -= 1

    if top <= bottom:
        for c in range(right, left - 1, -1):
            spiral.append(grid[bottom][c])
        bottom -= 1

    if left <= right:
        for r in range(bottom, top - 1, -1):
            spiral.append(grid[r][left])
        left += 1

print("Spiral Order:", spiral)
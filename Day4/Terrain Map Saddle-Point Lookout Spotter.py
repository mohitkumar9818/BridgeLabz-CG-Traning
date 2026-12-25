elev = [
    [3, 7, 8],
    [9, 11, 13],
    [15, 16, 17]
]

rows = len(elev)
cols = len(elev[0])
found = False

for r in range(rows):
    row_min = min(elev[r])
    for c in range(cols):
        if elev[r][c] == row_min:
            col_max = max(elev[i][c] for i in range(rows))
            if elev[r][c] == col_max:
                print(f"Saddle Point: {elev[r][c]} at (Row {r + 1}, Col {c + 1})")
                found = True

if not found:
    print("No Saddle Point found")
# Zone 1: (x1, y1) to (x2, y2)
x1, y1, x2, y2 = 0, 0, 5, 5
# Zone 2: (x3, y3) to (x4, y4)
x3, y3, x4, y4 = 3, 3, 8, 8

overlap_w = min(x2, x4) - max(x1, x3)
overlap_h = min(y2, y4) - max(y1, y3)

if overlap_w > 0 and overlap_h > 0:
    area = overlap_w * overlap_h
    print(f"Zones Overlap: Yes | Overlap Area: {area} sq.m")
else:
    print("Zones Overlap: No")
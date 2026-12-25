marks = [92, 88, 90]

pct = sum(marks) / len(marks)
score_10 = pct / 10.0

if any(m < 40 for m in marks):
    standing = "Fail"
elif score_10 >= 8.5 and all(m >= 50 for m in marks):
    standing = "First Division with Distinction"
elif score_10 >= 6.0 and score_10 >= 4.0:
    standing = "First Division"
elif score_10 >= 4.0:
    standing = "Pass"
else:
    standing = "Fail"

print(f"Percentage: {pct:.2f}% | Score: {score_10:.2f}/10 | Standing: {standing}")
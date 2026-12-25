profits = [-2, 1, -3, 4, -1, 2, 1, -5]

current_sum = profits[0]
best_sum = profits[0]

for val in profits[1:]:
    # Either extend the current streak or restart from today
    current_sum = max(val, current_sum + val)
    if current_sum > best_sum:
        best_sum = current_sum

print(f"Best Unbroken Streak Total: {best_sum}")
badges = [100, 4, 200, 1, 3, 2]

unique_nums = set(badges)
longest = 0

for num in unique_nums:
    # Start counting only from the beginning of a streak
    if (num - 1) not in unique_nums:
        current = num
        streak = 1

        while (current + 1) in unique_nums:
            current += 1
            streak += 1

        if streak > longest:
            longest = streak

print(f"Longest Consecutive Run Length: {longest}")
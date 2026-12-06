n = int(input())
collected = 0

for _ in range(n):
    parts = input().split()
    name = parts[0]
    taken = int(parts[1])
    returned = int(parts[2])

    if returned < taken:
        print(f"{name}: INVALID")
        continue

    days = returned - taken
    fine = 0
    if days > 14:
        fine += 2 * (min(days, 21) - 14)
    if days > 21:
        fine += 5 * (days - 21)
    if fine > 100:
        fine = 100

    collected += fine
    print(f"{name}: {days} days, fine {fine}")

print("Collected:", collected)

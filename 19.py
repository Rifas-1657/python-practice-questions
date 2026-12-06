balance = int(input())
n = int(input())

done = 0
blocked = 0
spent = 0

for trip in range(1, n + 1):
    start, end, hour = map(int, input().split())
    fare = 10 + 2 * abs(end - start)
    if 8 <= hour <= 10 or 17 <= hour <= 19:
        fare += 5

    if fare <= balance:
        balance -= fare
        spent += fare
        done += 1
        print(f"Trip {trip}: {fare} | Balance {balance}")
    else:
        blocked += 1
        print(f"Trip {trip}: BLOCKED (need {fare}, have {balance})")

print(f"Done {done}, Blocked {blocked}, Spent {spent}")

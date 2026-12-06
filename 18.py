def to_minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)

def parking_fee(minutes):
    if minutes <= 60:
        return 20
    extra = minutes - 60
    extra_hours = (extra + 59) // 60
    return 20 + 10 * extra_hours

n = int(input())
inside = {}
collected = 0

for _ in range(n):
    action, car, time = input().split()
    now = to_minutes(time)

    if action == "IN":
        if car in inside:
            print(car, "ALREADY INSIDE")
        else:
            inside[car] = now
    elif action == "OUT":
        if car not in inside:
            print(car, "NOT FOUND")
        else:
            stay = now - inside[car]
            fee = parking_fee(stay)
            collected += fee
            del inside[car]
            print(f"{car} paid {fee} for {stay} min")

print("Still inside:", len(inside))
print("Collected:", collected)

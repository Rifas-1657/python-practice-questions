n = int(input())
topper = "none"
topper_total = -1

for _ in range(n):
    parts = input().split()
    name = parts[0]
    marks = list(map(int, parts[1:6]))

    failed = []
    for i in range(5):
        if marks[i] < 35:
            failed.append(i)

    if len(failed) == 0:
        result = "PASS"
    elif len(failed) == 1 and marks[failed[0]] >= 30:
        marks[failed[0]] = 35
        result = "PASS (Grace)"
    else:
        result = "FAIL"

    total = sum(marks)
    print(f"{name}: Total {total}, {result}")

    if result != "FAIL" and total > topper_total:
        topper = name
        topper_total = total

print("Topper:", topper)

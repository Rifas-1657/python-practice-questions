n = int(input())
entries = list(map(int, input().split()))

present = {}
proxy = 0
for roll in entries:
    if roll < 1 or roll > n or roll in present:
        proxy += 1
    else:
        present[roll] = True

absent = []
for roll in range(1, n + 1):
    if roll not in present:
        absent.append(str(roll))

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", " ".join(absent))
print("Proxy:", proxy)

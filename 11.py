n, b = map(int, input().split())
spending = list(map(int, input().split()))

seen_count = {0: 1}
first_seen = {0: 0}
running = 0
count = 0
longest = 0

for i in range(1, len(spending) + 1):
    running += spending[i - 1]
    need = running - b
    if need in seen_count:
        count += seen_count[need]
        length = i - first_seen[need]
        if length > longest:
            longest = length
    seen_count[running] = seen_count.get(running, 0) + 1
    if running not in first_seen:
        first_seen[running] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)

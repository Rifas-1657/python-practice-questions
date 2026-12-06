capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))

total = 0
count = 0
for w in weights:
    if total + w > capacity:
        break
    total += w
    count += 1

if count == len(weights):
    print("ALL IN", total)
else:
    print(count, total, "WAITING", len(weights) - count)

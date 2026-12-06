n = int(input())
visitors = list(map(int, input().split()))

best_len = 1
best_start = 1
cur_len = 1
cur_start = 1

for i in range(1, len(visitors)):
    if visitors[i] > visitors[i - 1]:
        cur_len += 1
    else:
        cur_len = 1
        cur_start = i + 1
    if cur_len > best_len:
        best_len = cur_len
        best_start = cur_start

print(best_len, best_start)

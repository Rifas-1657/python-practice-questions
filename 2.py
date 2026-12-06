s = input().strip()

best_len = 0
best_start = 0
cur_len = 0
cur_start = 0

for i in range(len(s)):
    if s[i] == '0':
        if cur_len == 0:
            cur_start = i + 1
        cur_len += 1
        if cur_len > best_len:
            best_len = cur_len
            best_start = cur_start
    else:
        cur_len = 0

if best_len == 0:
    print("ALL LIT")
else:
    print(best_len, best_start)

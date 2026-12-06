n = int(input())
songs = input().split()

last_pos = {}
start = 0
best_len = 0
best_start = 0

for i in range(len(songs)):
    key = songs[i].lower()
    if key in last_pos and last_pos[key] >= start:
        start = last_pos[key] + 1
    last_pos[key] = i
    if i - start + 1 > best_len:
        best_len = i - start + 1
        best_start = start

print(best_len)
print(" ".join(songs[best_start:best_start + best_len]))

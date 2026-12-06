street = input().strip()

types_needed = len(set(street))
window = {}
have = 0
left = 0
best_len = len(street) + 1
best_start = 0

for right in range(len(street)):
    ch = street[right]
    window[ch] = window.get(ch, 0) + 1
    if window[ch] == 1:
        have += 1

    while have == types_needed:
        if right - left + 1 < best_len:
            best_len = right - left + 1
            best_start = left
        out = street[left]
        window[out] -= 1
        if window[out] == 0:
            have -= 1
        left += 1

print(best_len, best_start + 1)
print(street[best_start:best_start + best_len])

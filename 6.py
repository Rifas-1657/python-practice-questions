letters_on_key = {2: "abc", 3: "def", 4: "ghi", 5: "jkl",
                  6: "mno", 7: "pqrs", 8: "tuv", 9: "wxyz"}

table = {}
for key in letters_on_key:
    letters = letters_on_key[key]
    for pos in range(len(letters)):
        table[letters[pos]] = (key, pos + 1)
table[" "] = (0, 1)

message = input().strip().lower()

presses = []
seconds = 0
prev_key = None
for ch in message:
    if ch not in table:
        continue
    key, count = table[ch]
    presses.append(str(key) * count)
    seconds += count
    if key == prev_key:
        seconds += 2
    prev_key = key

print(" ".join(presses))
print(seconds)

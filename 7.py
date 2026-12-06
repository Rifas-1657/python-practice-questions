p = int(input())
n = int(input())
words = input().split()

said = {}
prev = ""
lost = False

for turn in range(1, len(words) + 1):
    word = words[turn - 1].lower()
    player = (turn - 1) % p + 1

    reason = ""
    if len(word) < 3:
        reason = "TOO SHORT"
    elif prev != "" and word[0] != prev[-1]:
        reason = "WRONG START"
    elif word in said:
        reason = "REPEATED"

    if reason != "":
        print(f"Player {player} loses at turn {turn}: {reason}")
        lost = True
        break

    said[word] = True
    prev = word

if not lost:
    longest = ""
    for w in words:
        if len(w) > len(longest):
            longest = w
    print("No one lost. Longest word:", longest)

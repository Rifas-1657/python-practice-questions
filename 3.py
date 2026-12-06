def is_palindrome(text):
    i = 0
    j = len(text) - 1
    while i < j:
        if text[i] != text[j]:
            return False
        i += 1
        j -= 1
    return True

t = int(input())
for _ in range(t):
    reading = int(input().strip())
    km = 0
    current = reading
    while True:
        current = (current + 1) % 1000000
        km += 1
        text = str(current).zfill(6)
        if is_palindrome(text):
            print(text, km)
            break

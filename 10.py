n = int(input())
coaches = list(map(int, input().split()))

total = sum(coaches)
if total % n != 0:
    print(-1)
else:
    target = total // n
    carry = 0
    moves = 0
    for c in coaches:
        carry += c - target
        moves += abs(carry)
    print(moves)

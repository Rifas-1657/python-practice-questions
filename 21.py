r, s = map(int, input().split())
hall = []
for _ in range(r):
    hall.append(["."] * s)

def row_name(index):
    return chr(ord("A") + index)

n = int(input())
for _ in range(n):
    parts = input().split()
    command = parts[0].upper()

    if command == "BOOK":
        row = ord(parts[1].upper()) - ord("A")
        seat = int(parts[2])
        count = int(parts[3])
        ok = 0 <= row < r and count >= 1 and seat >= 1 and seat + count - 1 <= s
        if ok:
            for k in range(seat - 1, seat - 1 + count):
                if hall[row][k] == "X":
                    ok = False
                    break
        if ok:
            for k in range(seat - 1, seat - 1 + count):
                hall[row][k] = "X"
            print(f"BOOKED {row_name(row)}{seat} to {row_name(row)}{seat + count - 1}")
        else:
            print("FAILED")

    elif command == "BEST":
        count = int(parts[1])
        found = False
        if count >= 1:
            for row in range(r):
                free_run = 0
                for k in range(s):
                    if hall[row][k] == ".":
                        free_run += 1
                    else:
                        free_run = 0
                    if free_run == count:
                        first = k - count + 1
                        for x in range(first, k + 1):
                            hall[row][x] = "X"
                        print(f"BEST {row_name(row)}{first + 1} to {row_name(row)}{k + 1}")
                        found = True
                        break
                if found:
                    break
        if not found:
            print("HOUSEFULL")

for row in range(r):
    print(row_name(row), "".join(hall[row]))

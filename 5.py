balls = input().split()

total = 0
wickets = 0
over_runs = 0
legal = 0
over_no = 0

for b in balls:
    if b == "W":
        wickets += 1
        legal += 1
    elif b == "Wd" or b == "Nb":
        total += 1
        over_runs += 1
    else:
        runs = int(b)
        total += runs
        over_runs += runs
        legal += 1

    if legal == 6:
        over_no += 1
        print(f"Over {over_no}: {over_runs} runs, Score {total}/{wickets}")
        over_runs = 0
        legal = 0

if legal > 0:
    print(f"Over {over_no + 1} ({legal} balls): {over_runs} runs, Score {total}/{wickets}")

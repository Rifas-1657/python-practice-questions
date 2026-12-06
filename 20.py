MIN_BALANCE = 500
accounts = {}

n = int(input())
for _ in range(n):
    parts = input().split()
    command = parts[0].upper()

    if command == "OPEN":
        name, amount = parts[1], int(parts[2])
        if name in accounts or amount < MIN_BALANCE:
            print(name, "CANNOT OPEN")
        else:
            accounts[name] = amount
            print(name, "OPENED", amount)

    elif command == "DEPOSIT":
        name, amount = parts[1], int(parts[2])
        if name not in accounts:
            print(name, "NO ACCOUNT")
        else:
            accounts[name] += amount
            print(name, "BALANCE", accounts[name])

    elif command == "WITHDRAW":
        name, amount = parts[1], int(parts[2])
        if name not in accounts:
            print(name, "NO ACCOUNT")
        elif accounts[name] - amount < MIN_BALANCE:
            print(name, "INSUFFICIENT")
        else:
            accounts[name] -= amount
            print(name, "BALANCE", accounts[name])

    elif command == "TRANSFER":
        sender, receiver, amount = parts[1], parts[2], int(parts[3])
        if sender not in accounts:
            print(sender, "NO ACCOUNT")
        elif receiver not in accounts:
            print(receiver, "NO ACCOUNT")
        elif accounts[sender] - amount < MIN_BALANCE:
            print(sender, "INSUFFICIENT")
        else:
            accounts[sender] -= amount
            accounts[receiver] += amount
            print(sender, "SENT", amount, "TO", receiver)

for name in sorted(accounts):
    print(name, accounts[name])

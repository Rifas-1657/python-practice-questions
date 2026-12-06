menu = [("T", "Tea", 10), ("C", "Coffee", 15), ("S", "Samosa", 12),
        ("V", "Vada", 8), ("P", "Puff", 20)]

qty = {}
for code, name, price in menu:
    qty[code] = 0

invalid = 0
for code in input().split():
    code = code.upper()
    if code in qty:
        qty[code] += 1
    else:
        invalid += 1

total = 0
for code, name, price in menu:
    if qty[code] > 0:
        amount = qty[code] * price
        total += amount
        print(f"{name} x {qty[code]} = {amount}")

print("Invalid codes:", invalid)
print("Total:", total)

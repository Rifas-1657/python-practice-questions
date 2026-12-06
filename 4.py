month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = ["Thursday", "Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday"]

date = input().strip()
parts = date.split("/")

valid = False
if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
    day = int(parts[0])
    month = int(parts[1])
    if 1 <= month <= 12 and 1 <= day <= month_days[month - 1]:
        valid = True

if not valid:
    print("Invalid Date")
else:
    day_number = day
    for m in range(month - 1):
        day_number += month_days[m]

    weekday = week[(day_number - 1) % 7]
    if weekday == "Saturday" or weekday == "Sunday":
        status = "Holiday"
    else:
        status = "Working"
    print(weekday, "Day", day_number, status)

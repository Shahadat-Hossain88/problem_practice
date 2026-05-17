"""
29. Smart Parking System

Problem Statement:
• Take vehicle type (bike / car / truck) and parking hours.
• Calculate total parking fee based on vehicle type and duration.
• Print total fee.

Acceptance Criteria:
• bike → 100 yen/hour
• car → 300 yen/hour
• truck → 500 yen/hour
• Other → Invalid vehicle type

Expected Output:
Enter vehicle type: car
Enter parking hours: 5
Total fee: 1500 yen

"""
while True:
    vehicle = input("Enter vehicle name (bike / car / truck):").lower().strip()
    valid = True
    for check in vehicle:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Please enter your vehicle name 'bike / car / truck'.")
        continue
    break

while True:
    hour = input("Enter parking hours:")
    valid = True
    for check in hour:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your parking hours in digit.")
        continue
    break
hour = int(hour)

total = 0
if vehicle == "bike":
    total= 100*hour
elif vehicle == "car":
    total = 300*hour
elif vehicle == "truck":
    total = 500*hour
else:
    print("Invalid vehicle type")
print("Total fee:", total)
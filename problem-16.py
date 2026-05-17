"""
16. Delivery Charge Calculator

Problem Statement:
• Take shopping amount.
• Orders above 5000 yen get free delivery.
• Otherwise, a delivery charge is applied.
• Print delivery result.

Acceptance Criteria:
• Amount > 5000 → Free Delivery
• Amount <= 5000 → Delivery Charge: 500 yen

Expected Output:
Enter amount: 7000
Free Delivery

"""
while True:
    amount = input("Enter amount:")
    valid = True
    for check in amount:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Please enter your correct amount in digit.")
        continue
    break
amount = int(amount)
if amount >5000:
    print("Free Delivery")
elif amount <= 5000:
    print("Delivery Charge: 500 yen")
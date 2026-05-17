"""
15. Mobile Recharge Bonus

Problem Statement:
• Take recharge amount.
• Provide bonus for recharge above 1000 yen.
• Print bonus result.

Acceptance Criteria:
• Amount > 1000 → Bonus Added: 100 yen
• Amount <= 1000 → No Bonus

Expected Output:
Enter recharge amount: 1500
Bonus Added: 100 yen

"""
while True:
    amount = input("Enter recharge amount:")
    valid = True
    for check in amount:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Please enter your correct amount in digit.")
        continue
    break
amount = int(amount)
if amount > 1000:
    amount = amount+100
    print(f"Bonus Added: 100 yen \nTotal amount {amount}")
elif amount <= 1000:
    print("no Bonus")
"""
21. Advanced E-commerce Discount System

Problem Statement:
• Take membership status and cart amount.
• Apply discount rules based on amount range.
• Print final payable bill.

Acceptance Criteria:
• Member + Amount >= 20,000  → 3% discount
• Member + Amount >= 10,000 → 2% discount
• Member + Amount < 10,000 → 1% discount
• Non-member → No discount (full price)

Expected Output:
Are you a member? yes
Enter amount: 30000
Final bill: 29100.0

"""
while True:
    while True:
        member = input("Are you a member? (yes/no) ").lower().strip()
        valid = True
        for check in member:
            if not check.isalpha():
                valid = False
        if not valid:
            print("Enter you membership in alphabate.")
            continue
        break
    while True:
        amount= input("Enter amount:")
        valid = True
        for check in amount:
            if not check.isdigit():
                valid = False
        if not valid:
            print("Enter your amount in digit.")
            continue
        break
    amount = int(amount)
    total = 0

    if member == "yes":
        if amount >= 20000:
            total = amount - amount*.03
            break
        elif amount >= 10000:
            total = amount - amount*.02
            break
        elif amount < 10000:
            total = amount - amount*.01
            break
    elif member == "no":
        total = amount
        break
    else:
        print("Enter you membership answer yes or no")
        continue

print("Final bill: ",total)
    





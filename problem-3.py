"""
3. Restaurant Membership Discount

Problem Statement:

• Take membership status (yes/no).

• Take total bill amount.

• Members get 10% discount.

• Non-members pay full price.

• Print final bill.

Acceptance Criteria:

• Member (yes): Final bill = bill amount × 0.90

• Non-member (no): Final bill = full bill amount

Expected Output:

Are you a member? yes

Enter bill amount: 5000

Final bill: 4500.0

"""



while True:
    status= input(" Are you a member? (yes/no):").lower()
    bill = int(input("Enter bill amount:  "))
    if status == "yes":
        total_bill = bill * 0.90
        break
    elif status == "no":
        total_bill = bill
        break
    else:
        print("Please give the input correctly")
        continue

print("Final bill = ", total_bill)
"""
17. Website Age Restriction

Problem Statement:
• Take user's age.
• Users below 13 cannot create accounts.
• Print account creation result.

Acceptance Criteria:
• Age >= 13 → Account creation allowed
• Age < 13 → Account creation denied

Expected Output:
Enter age: 12
Account creation denied

"""
while True:
    age = input("Enter age:")
    valid = True
    for check in age:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Please enter your correct age in digit.")
        continue
    break
age = int(age)
if age >= 13:
    print("Account creation allowed")
elif age < 13:
    print("Account creation denied")

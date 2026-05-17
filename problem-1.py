"""
1. Voting Eligibility Checker

Problem Statement:
• Take the user's age as input.
• Convert the input into integer.
• Check whether age is 18 or above.
• Print proper eligibility message.

Acceptance Criteria:
• Age >= 18 → Print: Eligible for voting
• Age < 18 → Print: Not eligible for voting

Expected Output:
Enter your age: 20
Eligible for voting

"""

while True:
    age = input("Enter age:")
    valid = True
    for check in age:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Enter your age in digit.")
        continue
    break
age = int(age)

if age >= 18:
    print("Eligible for voting")
elif 1 < age < 18 :
    print(" Not eligible for voting")
else:
    print("Please enter your age correctly")
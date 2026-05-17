"""
18. Salary Tax Calculator

Problem Statement:
• Take salary input.
• Calculate tax percentage based on salary range.
• Print the tax amount.

Acceptance Criteria:
• Salary > 1,000,000 → Tax rate: 30%
• Salary > 500,000 → Tax rate: 10%
• Salary <= 500,000 → Tax rate: 0% (No tax)

Expected Output:
Enter salary: 600000
Tax: 60000.0

"""

while True:
    salary = input("Enter salary:")
    valid = True
    for check in salary:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Please enter your correct salary in digit.")
        continue
    break
salary = int(salary)
tax = 0
if salary > 1000000:
    tax = salary*.3
    print(tax)
elif salary >500000:
    tax = salary*.1
    print(tax)
elif salary <= 500000:
    print("No Tax")



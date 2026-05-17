"""
24. Bank Loan Eligibility System

Problem Statement:
• Take salary and years of experience.
• Approve loan if both conditions are satisfied.
• Print loan result.

Acceptance Criteria:
• Salary >= 300,000 AND Experience >= 2 years → Loan Approved
• Salary < 300,000 → Salary requirement not met
• Experience < 2 → Experience requirement not met

Expected Output:
Enter salary: 400000
Enter experience: 3
Loan Approved

"""
while True:
    salary = input("Enter salary:")
    valid = True
    for check in salary:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your salary in digit.")
        continue
    break
salary = int(salary)
while True:
    experience = input("Enter experience:")
    valid = True
    for check in experience:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your experience in digit.")
        continue
    break
experience = int(experience)

# • Salary >= 300,000 AND Experience >= 2 years → Loan Approved
# • Salary < 300,000 → Salary requirement not met
# • Experience < 2 → Experience requirement not met

if salary >= 300000:
    if experience >= 2:
        print("Loan Approved")
    else:
        print("Experience requirement not met")    
elif salary < 300000:
    print("Salary requirement not met")



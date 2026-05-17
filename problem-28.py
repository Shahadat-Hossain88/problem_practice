"""
28. AI Course Enrollment System

Problem Statement:
• Take skill level (beginner / intermediate / advanced) and age.
• Approve enrollment according to conditions.
• Print enrollment result.

Acceptance Criteria:
• Skill: beginner AND age >= 18 → Enrollment Approved
• Skill: intermediate AND age >= 16 → Enrollment Approved
• Skill: advanced AND age >= 14 → Enrollment Approved
• Age below required threshold → Enrollment Denied
• Invalid skill level → Invalid Input

Expected Output:
Enter skill level: beginner
Enter age: 20
Enrollment Approved
"""

while True:
    skill = input("Enter Skill level (beginner / intermediate / advanced):").lower().strip()
    valid = True
    for check in skill:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Please enter your skill by 'beginner / intermediate / advanced'.")
        continue
    break

while True:
    age = input("Enter age:")
    valid = True
    for check in age:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your age in digit.")
        continue
    break
age = int(age)


if skill == "beginner":
    if age >= 18:
        print("Enrollment Approved")
    else:
        print("Enrollment Denied")
elif skill == "intermediate":
    if age >= 16:
        print("Enrollment Approved")
    else:
        print("Enrollment Denied")
elif skill == "advanced":
    if age >= 14:
        print("Enrollment Approved")
    else:
        print("Enrollment Denied")
else:
    print("Invalid Input")
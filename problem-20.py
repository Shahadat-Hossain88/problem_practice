"""
20. Student ID Checker

Problem Statement:
• Take student ID input.
• Check whether ID starts with '260'.
• Print validity message.

Acceptance Criteria:
• ID starts with '260' → Valid Student
• ID does not start with '260' → Invalid Student

Expected Output:
Enter student ID: 2600240464
Valid Student

"""
while True:
    id = input("Enter student ID:")
    valid = True
    for check in id:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Enter your student ID in digit.")
        continue
    break
if id[:3]== '260':
    print("valid student")
else:
    print("Invalid student")

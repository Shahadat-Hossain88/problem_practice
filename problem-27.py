"""
27. Smart Attendance System

Problem Statement:
• Take attendance percentage and assignment submission status (yes/no).
• Students need both conditions fulfilled for exam eligibility.
• Print eligibility result.

Acceptance Criteria:
• Attendance >= 75% AND assignment submitted (yes) → Eligible for final exam
• Attendance < 75% → Not eligible (low attendance)
• Assignment not submitted (no) → Not eligible (missing assignment)

Expected Output:
Enter attendance: 80
Assignment submitted? yes
Eligible for final exam

"""
while True:
    attendance = input("Enter attendance:")
    valid = True
    for check in attendance:
        if not check.isdigit():
            valid = False
    if not valid:
        print("Please enter your attendance in digit.")
        continue
    break
attendance = int(attendance)

while True:
    assignment = input("Assignment submitted? (yes/no):").lower().strip()
    valid = True
    for check in assignment:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Please enter your assignment by 'yes/no'.")
        continue
    break

if 100 >= attendance >= 75:
    if assignment =="yes":
        print("Eligible for final exam")
    else:
        print("Not eligible (missing assignment)")
elif attendance <75:
    print("Not eligible (low attendance)")
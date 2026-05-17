"""
25. Hospital Emergency Priority System

Problem Statement:
• Take age and emergency level (scale 1-10).
• Determine patient treatment priority.
• Print priority level.

Acceptance Criteria:
• Age >= 60 OR emergency level >= 7 → Priority Treatment
• Age >= 18 AND emergency level >= 4 → Normal Treatment
• Otherwise → Standard Queue

Expected Output:
Enter age: 65
Enter emergency level: 6
Priority Treatment

"""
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

while True:
    emergency_lvl = input("Enter emergency level:")
    valid = True
    for check in emergency_lvl:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your emergency level in digit.")
        continue
    break
emergency_lvl = int(emergency_lvl)


if age >= 60 or emergency_lvl >=7:
    print("Priority treatment")
elif age >= 18 and emergency_lvl >= 4:
    print("Normal Treatment")
else:
    print("Standard Queue")


"""
11. Bus Fare System

Problem Statement:
• Take passenger age.
• Calculate fare based on age category.
• Print the fare in yen.

Acceptance Criteria:
• Age <= 12 (Child) → Fare: 150 yen
• Age <= 17 (Teen) → Fare: 300 yen
• Age <= 59 (Adult) → Fare: 500 yen
• Age >= 60 (Senior) → Fare: 200 yen

Expected Output:
Enter age: 15
Bus fare: 300 yen
"""
while True:
    age = input("Enter age:")

    valid = True
    for check in age:
        if not '0'<=  check <= '9':
            valid = False
                
    if not valid:
        print("Enter your age in Digit.")
        continue

    age = int(age)
    if age <= 12:
        print(" Bus fare: 150 yen")
    elif age <= 17:
        print(" Bus fare: 300 yen")
    elif age <= 59:
        print(" Bus fare: 500 yen")
    elif age >= 60:
        print(" Bus fare: 200 yen")

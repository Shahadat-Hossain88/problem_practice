"""
8. Online Course Access

Problem Statement:
• Take age and country input.
• Access allowed if age >= 18 OR country is Japan.
• Print access message.

Acceptance Criteria:
• Age >= 18 OR country == 'Japan' → Access Granted
• Age < 18 AND country != 'Japan' → Access Denied

Expected Output:
Enter age: 17
Enter country: Japan
Access Granted

"""

while True:
    while True:
        age = (input("Enter age:"))
        age_valid = True
        for check in age:
            if not '0' <= check <= '9':
                print("Please enter your age correctly.")
                age_valid = False
                break
        if not age_valid:
            continue
        break
    age = int(age)
    while True:
        country = input("Enter country:").lower()
        country_valid = True
        for check in country:
            if not 'a' <= check <= 'z':
                print("Please enter your country name correctly.")
                country_valid = False
                break
        if not country_valid:
            continue
        break

    if age >= 18 or country =='japan':
        print("Access Granted")
    elif age <18 and country != 'japan':
        print("Access Denied")
    else:
        print("Enter correct age and country")
        continue

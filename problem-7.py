"""
7. Password Strength Checker

Problem Statement:
• Take password input.
• Password must be at least 8 characters long.
• Password must contain at least one digit.
• Print strength message.

Acceptance Criteria:
• Length >= 8 AND contains at least one digit → Strong Password
• Otherwise → Weak Password

Expected Output:
Enter password: hello123
Strong Password

"""
while True:
    password = input("Enter password:")
    valid = False
    char = False
    length= len(password)
    for check in password:
        if '0' <= check <= '9' :
            valid= True
        if 'a' <= check <= 'z':
            char = True
    if length>=8: 
        if valid and char:
            print("Strong Password")
        else:
            print("Weak Password")
    else:
        print("Enter your password at least 8 characters ")
        continue
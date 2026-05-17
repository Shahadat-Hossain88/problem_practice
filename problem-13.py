"""
13. Login System with Nested Conditions

Problem Statement:
• Take username and password.
• Verify username first, then verify password.
• Print login result.

Acceptance Criteria:
• Correct username: admin
• Correct password: 12345
• Both correct → Login Successful
• Wrong username → Invalid Username
• Wrong password → Wrong Password

Expected Output:
Enter username: admin
Enter password: 12345
Login Successful

"""
auth_username = "admin"
auth_password = "12345"

while True:
    username = input("Enter username:").lower()
    valid = True
    for check in username:
        if not check.isalnum():
            valid = False
    if not valid:
        print("Please enter your username correctly.")
        continue
    break
while True:
    password = input("Enter password:")
    valid = True
    for check in password:
        if not check.isalnum():
            valid = False
    if not valid:
        print("Please enter your password correctly.")
        continue
    break

if auth_username == username:
    if auth_password == password:
        print("Login Successful")
    else:
        print("Wrong Password")
else:
    print("Invalid username")
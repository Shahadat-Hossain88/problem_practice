"""
22. Smart Login Security System

Problem Statement:
• Take username, password, and OTP.
• Verify all credentials before login approval.
• Print login result.

Acceptance Criteria:
• Correct username: admin
• Correct password: 12345
• Correct OTP: 9999
• All three correct → Login Approved
• Wrong username → Invalid Username
• Wrong password → Wrong Password
• Wrong OTP → Invalid OTP

Expected Output:
Enter username: admin
Enter password: 12345
Enter OTP: 9999
Login Approved

"""
def get_username():
    while True:
        username = input("Enter username:").lower().strip()
        valid = True
        for check in username:
            if not check.isalnum() and not check in string.punctuation:
                valid = False
        if not valid:
            print("Enter you username with valid name.")
            continue
        return username

def get_password():
    while True:
        password = input("Enter password:")
        valid = True
        for check in password:
            if not check.isdigit() and check not in string.punctuation:
                valid = False
        if not valid:
            print("Enter your password in digit and special characters.")
            continue
        return password

def get_otp():
    while True:
        otp = input("Enter OTP:")
        valid = True
        for check in otp:
            if not check.isdigit():
                valid = False
        if not valid:
            print("Enter your OTP in digit.")
            continue
        
        return int(otp)


def login(username, password, otp):
    correct_username = "admin"
    correct_password= "12345"
    correct_otp = 9999

    username = username
    password = password
    otp = otp

    if username == correct_username:
        if password == correct_password:
            if otp == correct_otp:
                print("Login Approved")
            else:
                print("Invalid OTP")
                otp= get_otp()
                login(username, password, otp)
        else:
            print("Wrong Password")
            password= get_password()
            login(username, password, otp)
    else:
        print("Invalid Username")
        username=get_username()
        login(username, password, otp)
        

import string
username = get_username()
password = get_password()
otp = get_otp()

login(username, password, otp)


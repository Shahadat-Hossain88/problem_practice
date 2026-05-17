"""
10. Email Validator

Problem Statement:
• Take email input.
• Email must contain '@'.
• Email must end with '.com'.
• Print validity message.

Acceptance Criteria:
• Contains '@' AND ends with '.com' → Valid Email
• Missing '@' OR does not end with '.com' → Invalid Email

Expected Output:
Enter email: abc@gmail.com
Valid Email

"""
email = input("Enter email:")
valid = True

if email.find("@") != -1 and email[-4:] == '.com':
    print("Valid Email")
else: 
    print("Invalid Email")
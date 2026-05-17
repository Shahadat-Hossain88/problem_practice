"""
4. Username Validator

Problem Statement:

• Take username input.

• Username must contain only alphabets.

• Length must be at least 5 characters.

• Print validity message.

Acceptance Criteria:

• Only alphabets AND length >= 5 → Valid username

• Contains non-alphabets OR length < 5 → Invalid username

Expected Output:

Enter username: Refadul

Valid username

"""
# while True:
#     username = input("Enter username:" ).lower()
#     length = len(username)
#     valid= True

#     for ch in username:
#         if not 'a' <= ch <= 'z':
#             valid = False
    
#     if valid == False or length<5:
#         print("Invalid username")
#         continue
#     else:
#         print("Valid username")
#         break

while True:
    username = input("Enter username: ").lower()
    length = len(username)
    if username.isalpha() and length >=5:
        print("valid username")
        break
    else:
        print("Invalid username")
        continue


    
        










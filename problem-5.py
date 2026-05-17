"""
5. ATM PIN Verification

Problem Statement:

• Take PIN input.

• Verify entered PIN with the correct PIN.

• Print access message.

Acceptance Criteria:

• Correct PIN is: 1234

• Entered PIN == 1234 → Access Granted

• Entered PIN != 1234 → Access Denied

Expected Output:

Enter PIN: 1234

Access Granted

"""
# while True:

#     pin = int(input("Enter PIN: "))
#     actual_pin = 2345
#     if pin == actual_pin:
#         print("Access Granted")
#         break
#     elif pin != actual_pin:
#         print("Access Denied")
#         continue
   

actual_pin = 2345

while True:
    pin= input("Enter pin:")

    if not pin.isdigit():
        print("Enter Your PIN in correct digit.")
        continue
    pin = int(pin)
    if pin == actual_pin:
        print("Access Granted")
        break
    elif pin != actual_pin:
        print("Access Denied")
        continue



# Way 2
# actual_pin = 2345

# while True:
#     pin= input("Enter pin:")
#     valid = True

#     for digit in pin:
#         if not ('0' <= digit <= '9'):
#            print("Please enter your PIN correct digit")
#            valid = False
#            break

#     if not valid:
#         continue

#     pin = int(pin)
#     if pin == actual_pin:
#         print("Access Granted")
#         break
#     elif pin != actual_pin:
#         print("Access Denied")
#         continue


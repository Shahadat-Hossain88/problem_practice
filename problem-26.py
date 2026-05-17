"""
26. Flight Ticket System

Problem Statement:
• Take nationality and passport validity (yes/no).
• Allow booking only if passport is valid.
• Print booking result.

Acceptance Criteria:
• Passport valid (yes) → Ticket Booking Allowed
• Passport invalid (no) → Ticket Booking Denied

Expected Output:
Enter nationality: Bangladesh
Is passport valid? yes
Ticket Booking Allowed

"""
while True:
    nationality = input("Enter nationality:").lower().strip()
    valid = True
    for check in nationality:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Enter your nationality in alphabates")
        continue
    break
while True:
    passport_valid = input("Is passport valid? (yes/no)").lower().strip()
    valid = True
    for check in passport_valid:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Enter your passport is valid by' 'yes/no'")
        continue
    break

if passport_valid =="yes":
    print("Ticket Booking Allowed")
elif passport_valid == "no":
    print("Ticket Booking Denied")

    
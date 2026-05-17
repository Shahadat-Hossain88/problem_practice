"""
6. Electricity Bill Warning

Problem Statement:

• Take electricity unit input.

• Check whether usage exceeds 500 units.

• Print warning accordingly.

Acceptance Criteria:

• Units > 500 → Print: High Bill

• Units <= 500 → Print: Normal Bill

Expected Output:

Enter units: 700

High Bill

"""
while True:
    units = input("Enter units:")

    valid = True

    for check in units:
        if not '0' <= check <= '9':
            print("Please enter your electricity bill units in Digit.")
            valid = False
            break
    if not valid:
        continue

    units = int(units)
    if units <=0:
        print("Please enter your Bill in real Number")
        continue
    elif units <= 500:
        print("Normal Bill")
    else:
        print("High Bill")
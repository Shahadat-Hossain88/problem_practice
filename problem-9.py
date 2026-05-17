"""
9. Product Stock Checker

Problem Statement:
• Take product quantity input.
• Check whether quantity is greater than zero.
• Print stock status.

Acceptance Criteria:
• Quantity > 0 → In Stock
• Quantity <= 0 → Out of Stock

Expected Output:
Enter quantity: 5
In Stock

"""

while True:
    while True:
        quantity = input("Enter quantity:")
        quantity_valid = True
        for check in quantity:
            if not '0' <= check <= '9':
                print("Please enter your product quantity in digit.")
                quantity_valid = False
                break
        if not quantity_valid:
            continue
        break
    quantity = int(quantity)
    if quantity > 0:
        print("In Stock")
    else:
        print("Out of Stock")


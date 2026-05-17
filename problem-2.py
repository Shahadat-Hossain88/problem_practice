"""
2. Student Grade System

Problem Statement:

• Take student's marks as input.

• Use if-elif-else to determine grade.

• Print the grade based on marks.

Acceptance Criteria:

• Marks >= 90 → A+

• Marks >= 80 → A

• Marks >= 70 → B

• Marks >= 60 → C

• Marks < 60 → F (Fail)

Expected Output:

Enter your marks: 85

A

"""

marks = int(input("Enter Your Marks:"))

if marks >= 90:
    print("A+")
elif 90 > marks >= 80 :
    print("A")
elif 80 > marks >=70 :
    print("B")
elif 70 > marks >= 60:
    print("C")
else :
    print("F")


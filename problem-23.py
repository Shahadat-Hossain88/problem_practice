"""
23. University Admission System

Problem Statement:
• Take GPA and IELTS score.
• Check minimum eligibility requirements.
• Print admission result.

Acceptance Criteria:
• GPA >= 3.5 AND IELTS >= 6.5 → Eligible for admission
• GPA < 3.5 → GPA requirement not met
• IELTS < 6.5 → IELTS requirement not met

Expected Output:
Enter GPA: 3.8
Enter IELTS: 7
Eligible for admission

"""
while True:
    gpa = input("Enter GPA:")
    valid = True
    for check in gpa:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your GPA in digit.")
        continue
    break
gpa = float(gpa)
while True:
    ielts = input("Enter IELTS:")
    valid = True
    for check in ielts:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your GPA in IELTS score.")
        continue
    break
ielts = float(ielts)

if gpa <= 4:
    if  gpa >= 3.5:
        if 9 >= ielts >= 6.5:
            print("Eligible for admission")
        else:
            print("Enter your IELTS score correctly.")
    elif gpa < 3.5:
        print("GPA requirement not met.")
    elif ielts < 6.5:
        print("IELTS requirement not met")
else:
    print("Enter your GPA correctly")

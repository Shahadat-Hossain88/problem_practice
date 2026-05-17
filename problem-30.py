"""
30. Smart Software Engineer Recruitment System

Problem Statement:
• Take Python skill score, problem solving score, communication skill (good/bad), and
years of experience.
• Check all hiring conditions.
• Print recruitment result.

Acceptance Criteria:
• Python skill score >= 80
• Problem solving score >= 75
• Communication skill == good
• Years of experience >= 2
• All 4 conditions met → Selected for Final HR Round
• Any condition fails → Not Selected

Expected Output:
Enter Python skill score: 85
Enter problem solving score: 80
Enter communication skill (good/bad): good
Enter years of experience: 2
Selected for Final HR Round

"""

while True:
    python_skill = input("Enter python_skill score:")
    valid = True
    for check in python_skill:
        if not check.isdigit() :
            valid = False
    if not valid:
        print("Enter your python skill score in digit.")
        continue
    break
python_skill = int(python_skill)

while True:
    problem_solving = input("Enter problem solving score:")
    valid = True
    for check in problem_solving:
        if not check.isdigit() :
            valid = False
    if not valid:
        print("Enter your problem solving score.")
        continue
    break
problem_solving = int(problem_solving)

while True:
    communication_skill = input("Enter communication skill (good/bad):").lower().strip()
    valid = True
    for check in communication_skill:
        if not check.isalpha():
            valid = False
    if not valid:
        print("Enter your communication skill score in digit.")
        continue
    break
while True:
    experience = input("Enter experience:")
    valid = True
    for check in experience:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your experience in digit.")
        continue
    break
experience = int(experience)


if python_skill >= 80 and problem_solving >=75 and communication_skill =="good" and experience >= 2:
    print("Selected for final HR Round")
else:
    print("Not Selected")

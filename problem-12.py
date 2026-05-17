"""
12. Movie Ticket Eligibility

Problem Statement:
• Take age input.
• Only users aged 18 or above can watch the movie.
• Print eligibility message.

Acceptance Criteria:
• Age >= 18 → You can watch the movie
• Age < 18 → You cannot watch the movie

Expected Output:
Enter age: 22
You can watch the movie


"""
while True:
    age = input("Enter age:")
    valid = True
    for check in age:
        if not check.isdigit() and not check == '.':
            valid = False
    if not valid:
        print("Enter your age in digit.")
        continue
    break
age = int(age)

if age >= 18:
    print("You can watch the movie")
elif age < 18:
    print("You cannot watch the movie")

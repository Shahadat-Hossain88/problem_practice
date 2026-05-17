"""
19. Traffic Signal System

Problem Statement:
• Take traffic signal color.
• Print appropriate action.

Acceptance Criteria:
• green → Go
• yellow → Slow Down
• red → Stop
• Other → Invalid Signal

Expected Output:
Enter signal: green
Go

"""
while True:
    while True:
        signal = input("Enter signal:").lower().strip()
        valid = True
        for check in signal:
            if not check.isalpha():
                valid = False
        if not valid:
            print("Enter your signal color in alphabate.")
            continue
        break
    if signal == "green":
        print("Go")
    elif signal == "yellow":
        print("Slow Down")
    elif signal == "red":
        print("Stop")
    else:
        print("Invalid Signal")
        continue
    break
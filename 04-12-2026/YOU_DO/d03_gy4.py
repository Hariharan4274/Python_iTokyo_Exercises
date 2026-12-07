# File: d03_gy4.py - Day 03 Game YOU DO Q4: Check a computer overshoot
# Program starts here

# Set goal square and fixture positions
GOAL_SQUARE = 100
player_position = 94
computer_position = 98

print("Finish-rule check")

# Read computer's die roll
computer_roll = int(input("Enter computer die [1-6]: "))
candidate_position = computer_position + computer_roll

# Check overshoot rule for computer
if candidate_position > GOAL_SQUARE:
    print(f"Computer at {computer_position}: overshoot")
else:
    old_position = computer_position
    computer_position = candidate_position
    print(f"Computer moves: {old_position} → {computer_position}")

# Display both positions
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

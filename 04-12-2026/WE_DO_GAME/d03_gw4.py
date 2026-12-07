# File: d03_gw4.py - Day 03 Game WE DO Q4: Leave the active position unchanged on overshoot
# Program starts here

# Set goal square and fixture positions
GOAL_SQUARE = 100
player_position = 97
computer_position = 92

print("Finish-rule check")

# Read Maya's die roll
player_roll = int(input("Enter Maya's die [1-6]: "))
candidate_position = player_position + player_roll

# Check overshoot rule
if candidate_position > GOAL_SQUARE:
    print(f"Maya at {player_position}: overshoot")
else:
    old_position = player_position
    player_position = candidate_position
    print(f"Maya moves: {old_position} → {player_position}")

# Display both positions
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

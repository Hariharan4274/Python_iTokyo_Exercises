# File: d03_gw5.py - Day 03 Game WE DO Q5: Win on an exact landing at 100
# Program starts here

# Set goal square, winner variable, and fixture positions
GOAL_SQUARE = 100
player_position = 97
computer_position = 92
winner = ""

print("Finish-rule check")

# Read Maya's die roll
player_roll = int(input("Enter Maya's die [1-6]: "))
candidate_position = player_position + player_roll

# Check overshoot or exact win
if candidate_position > GOAL_SQUARE:
    print(f"Maya at {player_position}: overshoot")
elif candidate_position == GOAL_SQUARE:
    old_position = player_position
    player_position = candidate_position
    winner = "Maya"
    print(f"Maya at {old_position}: wins at {GOAL_SQUARE}")
else:
    old_position = player_position
    player_position = candidate_position
    print(f"Maya moves: {old_position} → {player_position}")

# Display both positions and stop if Maya wins
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

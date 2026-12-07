# File: d03_gy1.py - Day 03 Game YOU DO Q1: Continue the main game with Maya's next turn
# Program starts here

# Resume at Maya 7 and Computer 7
player_position = 7
computer_position = 7

print("Main game resumes")

# Read Maya's die roll and update only Maya's position
player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll

# Display move and both positions
print(f"Maya moves: {old_position} → {player_position}")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

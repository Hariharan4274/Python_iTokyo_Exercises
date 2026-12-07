# File: d03_gy2.py - Day 03 Game YOU DO Q2: Continue with the computer's next turn
# Program starts here

# Saved positions after Maya moved to 9
player_position = 9
computer_position = 7

# Read computer's die roll and update computer's position
computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll

# Display move and both positions
print(f"Computer moves: {old_position} → {computer_position}")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

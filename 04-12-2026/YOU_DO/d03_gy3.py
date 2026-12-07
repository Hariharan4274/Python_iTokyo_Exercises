# File: d03_gy3.py - Day 03 Game YOU DO Q3: Track both sides through one more round
# Program starts here

# Saved positions before the next round
player_position = 9
computer_position = 13

# Maya's turn
player_roll = int(input("Enter Maya's die [1-6]: "))
old_position = player_position
player_position = player_position + player_roll
print(f"Maya moves: {old_position} → {player_position}")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Computer's turn
computer_roll = int(input("Enter computer die [1-6]: "))
old_position = computer_position
computer_position = computer_position + computer_roll
print(f"Computer moves: {old_position} → {computer_position}")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

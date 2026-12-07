# File: d03_gw3.py - Day 03 Game WE DO Q3: Keep both positions across another round
# Program starts here

# Both tokens start on square 1
player_position = 1
computer_position = 1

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

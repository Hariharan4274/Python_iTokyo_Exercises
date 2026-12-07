# File: d03_gw2.py - Day 03 Game WE DO Q2: Check the computer's first board entry
# Program starts here

# Starting positions (0 means off the board)
player_position = 0
computer_position = 0

# Maya's turn
player_roll = int(input("Enter Maya's die [1-6]: "))
if player_position == 0:
    if player_roll == 1:
        player_position = 1
        print(f"Maya enters: 0 → {player_position}")
    else:
        print("Maya stays at 0")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Computer's turn
computer_roll = int(input("Enter computer die [1-6]: "))
if computer_position == 0:
    if computer_roll == 1:
        computer_position = 1
        print(f"Computer enters: 0 → {computer_position}")
    else:
        print("Computer stays at 0")
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

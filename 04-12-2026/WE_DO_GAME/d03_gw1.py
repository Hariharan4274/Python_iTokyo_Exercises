# File: d03_gw1.py - Day 03 Game WE DO Q1: Check Maya's first board entry
# Program starts here

# Starting positions (0 means off the board)
player_position = 0
computer_position = 0

# Read Maya's die roll
player_roll = int(input("Enter Maya's die [1-6]: "))

# Apply board-entry rule for Maya
if player_position == 0:
    if player_roll == 1:
        candidate_position = 1
        player_position = candidate_position
        print(f"Maya enters: 0 → {player_position}")
    else:
        print("Maya stays at 0")

# Display both positions
print(f"Positions: Maya {player_position}, Computer {computer_position}")

# Program ends here

# File: d02_gw3.py - Day 02 Game WE DO Q3: Read the first player's die value
# Program starts here

# Store game title and starting positions
game_title = "Snakes and Ladders"
player_position = 0
computer_position = 0

# Print opening lines
print(game_title)
print("Two players race to square 100")

# Read and display both player names
first_player_name = input("Enter the First Player: ")
second_player_name = input("Enter the Second Player: ")
print("First Player:", first_player_name)
print("Second Player:", second_player_name)

# Read and display first player's die value
player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll:", player_die_value)

# Program ends here

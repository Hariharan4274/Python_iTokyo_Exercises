# File: d02_gy1.py - Day 02 Game YOU DO Q1: Display the matchup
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

# Read and display both die values
player_die_value = int(input("Enter player die [1-6]: "))
print("Player roll:", player_die_value)

computer_die_value = int(input("Enter computer die [1-6]: "))
print("Computer roll:", computer_die_value)

# Print setup and roll summary
print("Setup and rolls")
print("First Player:", first_player_name)
print("Second Player:", second_player_name)
print("Player roll:", player_die_value)
print("Computer roll:", computer_die_value)

# Build and print the matchup line
matchup_line = first_player_name + " vs " + second_player_name
print("Matchup:", matchup_line)

# Program ends here

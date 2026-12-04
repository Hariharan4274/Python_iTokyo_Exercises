'''
Day 2 We_Do_Game: 05
This program prints game title, description and get first player's and second player's name and prints it's name.Set the player's position to 0. Fetch the player's die value and print it.
Set the Computer's position to 0. Fetch the Computer's die value and print it. Print the "Setup and Rolls", First and Second player's name, die roll.
'''
#Program Starts
game_title="Snakes and Ladders"
print(game_title)
print("Two Players race to square 100")
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print(f"First Player: {first_player_name}")
print(f"Second Player: {second_player_name}")
player_position=0
computer_position=0
player_die_value=int(input("Enter player die [1-6]: "))
print(f"Player roll: {player_die_value}")
computer_die_value=int(input("Enter computer die [1-6]: "))
print(f"Computer roll: {computer_die_value}")
print()
print("Setups and rolls")
print(f"First Player: {first_player_name}")
print(f"Second Player: {second_player_name}")
print(f"Player roll: {player_die_value}")
print(f"Computer roll: {computer_die_value}")
#Program Ends
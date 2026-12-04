'''
Day 2 We_Do_Game: 03
This program prints game title, description and get first player's and second player's name and prints it's name.Set the player's position to 0. Fetch the player's die value and print it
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
player_die_value=int(input("Enter player die [1-6]: "))
print(f"Player roll: {player_die_value}")
#Program Ends
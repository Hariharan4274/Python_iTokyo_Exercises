"""
Day 2-->Qn5

This Program print Game Title followed by Slogan and

Read the first player and Second player name and confirm both names

Initially set the position of Player and Computer as 0

Read both player and computer die value from 1 to 6 and confirm both values

Print the setup and roll summary

Print the matchup line

Print the starting position of the player and computer

Print the goal square and next player

Print the turn order and queued rolls

"""
#Program Starts

game_title="""Snakes and Ladders
Two players race to square 100"""
print(game_title)
first_player_name=input("Enter the First Player: ")
second_player_name=input("Enter the Second Player: ")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
player_position=0
player_die_value=int(input("Enter player die[1-6]: "))
print("Player roll: ",player_die_value)
computer_position=0
computer_die_value=int(input("Enter computer die[1-6]: "))
print("Computer roll: ",computer_die_value)
print("")
print("Setup and rolls")
print("First Player: ",first_player_name)
print("Second Player: ",second_player_name)
print("Player roll: ",player_die_value)
print("Computer roll: ",computer_die_value)
matchup_line="Matchup: "+first_player_name +" vs "+second_player_name
print("")
print(matchup_line)
print("")
print("Starting positions")
print(first_player_name,": ",player_position)
print(second_player_name,": ",computer_position)
Goal_Square=100
print("Goal square: ",Goal_Square)
active_side=first_player_name
print("Next turn: ",active_side," (die" ,player_die_value,")")
print("Following turn: ",second_player_name," (die" ,computer_die_value,")")

#Program Ends   
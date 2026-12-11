
p1 = 0
p2 = 0
turn = 1  
while True:
  roll = int(input("Enter the die value (1-6): "))
  if turn == 1:
      if p1 == 0:
          if roll == 1:
              p1 = 1
              print(f"Player 1 moves from 0 to {p1}")
      elif p1 + roll <= 20:
          p1 += roll
          print(f"Player 1 moves from {p1-roll} to {p1}")

      if p1 == 20:
          print("Player 1 wins")
          break
      turn = 2
  else:
      if p2 == 0:
          if roll == 1:
              p2 = 1
              print(f"Player 2 moves from 0 to {p1}")
      elif p2 + roll <= 20:
          p2 += roll
          print(f"Player 2 moves from {p2-roll} to {p2}")
      
      if p2 == 20:
          print("Player 2 wins")
          break
      turn = 1

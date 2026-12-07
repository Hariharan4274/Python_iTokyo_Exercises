for row in range(1, 4):
  for col in range(1, 4):
    if not row == col:
      print("*", end=" ")
    else:
      print("1", end=" ") 
  print()

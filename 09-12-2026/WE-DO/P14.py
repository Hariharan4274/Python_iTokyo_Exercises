weight = int(input("Enter a weight: "))
is_fragile = int(input("Is it fragile or not? (0/1): "))
if weight<=20:
  match is_fragile:
    case 0:
      print("Standard Packing")
    case 1:
      print("Padded Packing")
    case _:
      print("Invalid code")
else:
  print("Rejected")
side_1 = int(input("Enter a number of side 1: "))
side_2 = int(input("Enter a number of side 2: "))
side_3 = int(input("Enter a number of side 3: "))

print("Valid Triangle" if (side_1+side_2)>side_3 and (side_2+side_3)>side_1 and (side_3+side_1)>side_2 else "Not a valid triangle" )
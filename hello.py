for i in range(1,11):
    print(i, end=" ")
print()
for i in range(2,11,2):
    print(i, end=" ")
print()
for i in range(10,0,-1):
    print(i, end=" ")
print()
for i in range(10,0,-2):
    print(i, end=" ")
print()
for i in range(1,11):
   print(i, end=" ") if i % 2 == 0 else print("", end="")
print()
for i in range(1,101):
  print(i, end=" ") if i % 5 != 0 else print("", end="")

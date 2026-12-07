userInput = int(input("Enter the value"))
for i in range(1, 101):
  if i==userInput:
    break
  if  i%5==0:
    continue;
  print(i, end=" ")
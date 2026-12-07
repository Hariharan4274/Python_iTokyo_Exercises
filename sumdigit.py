userInput = int(input("Enter the value"))
rem = 0
while(userInput>0):
  rem+=userInput%10
  userInput/=10
print(int(rem))
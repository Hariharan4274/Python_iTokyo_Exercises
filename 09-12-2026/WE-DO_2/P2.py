user_sec = int(input("Enter the seconds: "))
mins = 0
while(user_sec>=60):
  user_sec-=60
  mins+=1
print(f'{mins} Minutes : {user_sec} Seconds')
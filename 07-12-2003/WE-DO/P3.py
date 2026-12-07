start = 1
total = 0
count = 0
while(start!=0):
  temp_ip=int(input("Enter the number: "))
  if(temp_ip>0):
    count+=1
    total+=temp_ip
  start=temp_ip

print(f"Accepted: {count}, Total: {total}")
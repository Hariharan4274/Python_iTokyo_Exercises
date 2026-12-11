age=int(input("Enter a age: "))
badge=int(input("Enter a flag (0/1): "))

if(badge):
  print("Access Granted") if age>=18 else print("Requirement is not met")
else:
  print("Missing Badge")
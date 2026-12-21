age=int(input("Enter a age: "))
if(age<18):
    raise ValueError("Age must be above 18")
else:
  print("Eligible")

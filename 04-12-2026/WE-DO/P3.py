age=int(input("Enter the age:"))
if(age>=0 and age<=120):
  print("Eligible to vote" if age>=18 else "Not eligible to vote")
else:
  print("Invalid Input")
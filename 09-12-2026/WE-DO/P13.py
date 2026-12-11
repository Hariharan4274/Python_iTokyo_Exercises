visitors = int (input("Enter the number of visitors waiting: "))
counters = int (input("Enter the number of open counters: "))
if visitors>10:
  print("Open Another Counter")
if counters==0:
    print("Call Supervisor")
if not (visitors>10 and counters==0):
  print("No Action Needed")
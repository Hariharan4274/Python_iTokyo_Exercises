course = input("Enter the course code: ")
match course:
  case 'PY':
    print("Python")
  case 'DB':
    print("Database")
  case 'JV':
    print("Java")
  case _:
    print("Invalid Course Code")
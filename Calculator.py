def add(a, b):
  return a+b
def mul(a, b):
  return a*b
def sub(a, b):
  return a-b
def div(a, b):
  try:
    result = a/b
  except ZeroDivisionError:
    print("Divison by zero is not possible")
  else:
    return result


print("-"*10+"CALCULATOR"+"-"*10)
print("CHOOSE YOUR OPERATION")
print("1. ADDITION")
print("2. SUBRACTION")
print("3. MULTIPLICATION")
print("4. DIVISIION")
print("5. EXIT")
print("-"*10+"CALCULATOR"+"-"*10)

try:
  choice = int(input("Enter your choice: "))
except ValueError:
  print("Enter a Correct Choice Value")
match choice:
  case 1:
    print("-"*10+"ADDITION"+"-"*10)
    try:
      a=int(input("Enter first number: "))
      b=int(input("Enter second number: "))
    except ValueError:
      print("Enter a valid number")
    else:
      print("Answer is ",add(a,b))
  case 2:
    print("-"*10+"SUBRACTION"+"-"*10)
    try:
      a=int(input("Enter first number: "))
      b=int(input("Enter second number: "))
    except ValueError:
      print("Enter a valid number")
    else:
      print("Answer is ",sub(a,b))
  case 3:
    print("-"*10+"MULTIPLICATION"+"-"*10)
    try:
      a=int(input("Enter first number: "))
      b=int(input("Enter second number: "))
    except ValueError:
      print("Enter a valid number")
    else:
      print("Answer is ",mul(a,b))
  case 4:
    print("-"*10+"DIVISION"+"-"*10)
    try:
      a=int(input("Enter first number: "))
      b=int(input("Enter second number: "))
    except ValueError:
      print("Enter a valid number")
    else:
      print("Answer is ",div(a,b))
  case 5:
    print("Thank You for using this. Exiting Calcluator....")
import add
import div
import mul
import sub

while True:
  print("\n--- Calculator Menu ---")
  print("1. Addition")
  print("2. Subtraction")
  print("3. Multiplication")
  print("4. Division")
  print("5. Exit")

  choice = input("Enter your choice (1-5): ")

  if choice == "5":
    print("Exiting the calculator...")
    break

  if choice in ("1", "2", "3", "4"):
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
      print("Result:", add.calculate(num1, num2))
    elif choice == "2":
      print("Result:", sub.calculate(num1, num2))
    elif choice == "3":
      print("Result:", mul.calculate(num1, num2))
    elif choice == "4":
      print("Result:", div.calculate(num1, num2))
  else:
    print("Invalid choice! Please select 1-5.")

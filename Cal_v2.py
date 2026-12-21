def add(a, b):
    return a + b

def sub(a, b):
    return a - b

try:
    with open("values.txt", "r") as file:
        content = file.read().strip()
        total = int(content) if content else 0
except (FileNotFoundError, ValueError):
    total = 0

choice = 0
print("-" * 10 + "CALCULATOR" + "-" * 10)
print("CHOOSE YOUR OPERATION")
print("1. ADDITION")
print("2. SUBTRACTION")
print("3. EXIT\n")

while choice != 3:
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid menu option (1, 2, or 3).")
        continue

    match choice:
        case 1:
            print("-" * 10 + "ADDITION" + "-" * 10)
            try:
                a = int(input("Enter a number: "))
                total = add(total, a)
            except ValueError:
                print("Enter a valid number")

        case 2:
            print("-" * 10 + "SUBTRACTION" + "-" * 10)
            try:
                a = int(input("Enter a number: "))
                total = sub(total, a)
            except ValueError:
                print("Enter a valid number")

        case 3:
            print("Exiting calculator...")
            break

        case _:
            print("Invalid choice. Please select 1, 2, or 3.")

    
    with open("values.txt", "w") as file:
        file.write(str(total))

    print(f"Total: {total}\n")

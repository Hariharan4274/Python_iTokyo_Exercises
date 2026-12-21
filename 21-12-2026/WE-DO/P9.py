try:
    with open("21-12-2026\WE-DO\students.txt", "r") as file:
        lines = file.read()
        print(lines)
except FileNotFoundError:
    print("Error: The file 'students.txt' was not found.")

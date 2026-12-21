names = input("Student names: ").split()

with open("21-12-2026\WE-DO\students.txt", "a") as file:
    for name in names:
        file.write(name + "\n")

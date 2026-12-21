names_input = input("Student names: ")
names_list = [name + "\n" for name in names_input.split()]

with open("21-12-2026\WE-DO\students.txt", "w") as file:
    file.writelines(names_list)

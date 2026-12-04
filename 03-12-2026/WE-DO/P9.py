
name1 = input()
mark1 = float(input())
name2 = input()
mark2 = float(input())

print("{:<10} {:>9}".format("Name", "Mark"))
print("-" * 20)
print("{:<10} {:>9.2f}".format(name1, mark1))
print("{:<10} {:>9.2f}".format(name2, mark2))

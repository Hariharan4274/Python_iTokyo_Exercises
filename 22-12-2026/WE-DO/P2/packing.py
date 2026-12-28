import math as m

count = int(input("Enter number of items: "))
capacity = int(input("Enter carton capacity: "))
cartons = m.ceil(count / capacity)
print("Cartons needed:", cartons)

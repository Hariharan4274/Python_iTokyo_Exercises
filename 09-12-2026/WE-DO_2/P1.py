carton_count = int(input("Enter the count of carton: "))
carton_capacity = int(input("Enter the capacity of carton: "))
total = 0

while carton_count>carton_capacity:
  carton_count-=carton_capacity
  total+=1

print(f'Total boxes: {total}, Remaining Cartons: {carton_count}')

entries = ["3", "abc", "0", "8"]
valid_orders = 0

for entry in entries:
    try:
       
        quantity = int(entry)
    except ValueError:
       
        print(f"Entry '{entry}' -> Failure Category: Invalid Text/Format")
        continue

   
    if quantity < 1 or quantity > 10:
        print(f"Entry '{entry}' -> Failure Category: Out of Range (must be 1-10)")
    else:
        valid_orders += 1
print()
print(f"Total Valid Orders: {valid_orders}")

fees = {"Python": 2500, "C++": 2000, "SQL": 1800}


print("Initial courses and fees:")
for course, fee in fees.items():
  print(f"{course}: {fee}")

print()

print("Course names:", list(fees.keys()))
print("Fees:", list(fees.values()))


java_fee = fees.get("Java", "Not offered")
print("\nJava fee:", java_fee)


fees.update({"Python": 2700, "Git": 1200})


sql_fee = fees.pop("SQL")
print(f"\nRemoved SQL (previous fee: {sql_fee})")


del fees["C++"]


print("\nFinal courses and fees:")
for course, fee in fees.items():
  print(f"{course}: {fee}")

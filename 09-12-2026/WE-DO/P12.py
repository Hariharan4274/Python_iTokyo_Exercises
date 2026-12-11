meal_count = int(input("Enter the meal count: "))
meal_price = float(input("Enter the meal price: "))
t_price = meal_price*meal_count
print(f"{t_price:.2f}")
print(f"Type of the price is {type(t_price)}")
def calculate_bill(bill, discount):
    discount_amount = bill * discount / 100
    final_bill = bill - discount_amount
    return final_bill

def display_bill(bill, discount, prepaid):
    final_bill = calculate_bill(bill, discount)
    balance = final_bill - prepaid

    print("Original Bill:", bill)
    print("Discount:", discount, "%")
    print("Discounted Bill:", final_bill)
    print("Prepaid Amount:", prepaid)
    print("Balance Due:", balance)

display_bill(800, 10, 200)

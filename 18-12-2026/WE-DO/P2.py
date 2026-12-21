try:
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))
    result = a/b
except ValueError:
    print("Enter the correct value")
except ZeroDivisionError:
    print("You have entered second argument as 0")
else:
    print("Result: ", result)
def process_divisions(pairs):
    for a_str, b_str in pairs:
        print(f"Input: {a_str} and {b_str}")
        try:
            num1 = int(a_str)
            num2 = int(b_str)
            result = num1 / num2
        except ValueError:
            print("Error: Invalid integer input.")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        else:
            print(f"Result: {result}")
        finally:
            print("Status: Attempt completed.\n")


test_pairs = [
    ("8", "2"),
    ("5", "0"),
    ("x", "2")
]

process_divisions(test_pairs)

def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

def count_numbers(start, end):
    prime_count = 0
    composite_count = 0

    for num in range(start, end + 1):
        if check_prime(num):
            prime_count = prime_count + 1
        elif num > 1:
            composite_count = composite_count + 1

    print("Prime Count:", prime_count)
    print("Composite Count:", composite_count)

count_numbers(1, 10)

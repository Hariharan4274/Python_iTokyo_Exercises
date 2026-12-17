def check_prime(n):
    if n <= 1:
        return "Not a Prime Number"

    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count = count + 1

    if count == 2:
        return "Prime Number"
    else:
        return "Not a Prime Number"

num = int(input("Enter a number: "))
print(check_prime(num))

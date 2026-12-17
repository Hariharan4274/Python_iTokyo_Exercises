def check_prime(n):
    if n <= 1:
        print("Not a Prime Number")
    else:
        count = 0
        for i in range(1, n + 1):
            if n % i == 0:
                count = count + 1

        if count == 2:
            print("Prime Number")
        else:
            print("Not a Prime Number")

num = int(input("Enter a number: "))
check_prime(num)

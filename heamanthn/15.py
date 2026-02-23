num = int(input("Enter a number: "))

if num < 0:
    print(num, "is NOT a prime number (Negative numbers are not prime)")
elif num == 0 or num == 1:
    print(num, "is NOT a prime number")
elif num == 2:
    print("2 is a PRIME number")
else:
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, "is a PRIME number")
    else:
        print(num, "is NOT a prime number")
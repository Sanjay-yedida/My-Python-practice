number = int(input("Enter a number: "))
if number == 1:
    print(f"{number} is neither prime nor composite.")
elif number < 1:
    print(f"{number} is not a prime number.")
else:
    is_prime = True
    for i in range(2,number//2 + 1):
        if number % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{number} is a prime number.")
    else:
        print(f"{number} is not a prime number.")
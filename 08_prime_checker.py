def is_prime(number: int) -> bool:
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True

def main():
    number = int(input("Enter an integer: "))
    print("Prime" if is_prime(number) else "Not prime")

if __name__ == "__main__":
    main()

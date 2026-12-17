def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result

def main():
    try:
        number = int(input("Enter a non-negative integer: "))
        print(f"{number}! = {factorial(number)}")
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()

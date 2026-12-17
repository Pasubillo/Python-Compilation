def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Divisor cannot be zero.")
    return a / b

def main():
    try:
        print(divide(10, 2))
        print(divide(5, 0))
    except ZeroDivisionError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()

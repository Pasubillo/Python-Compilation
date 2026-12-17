def calculate(a: float, operator: str, b: float) -> float:
    if operator == "+": return a + b
    if operator == "-": return a - b
    if operator == "*": return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b
    raise ValueError("Unsupported operator.")

def main():
    try:
        a = float(input("First number: "))
        operator = input("Operator (+ - * /): ").strip()
        b = float(input("Second number: "))
        print("Result:", calculate(a, operator, b))
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()

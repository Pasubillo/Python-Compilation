def fibonacci(count: int) -> list[int]:
    if count < 0:
        raise ValueError("Count cannot be negative.")
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence

def main():
    count = int(input("Number of terms: "))
    print(*fibonacci(count))

if __name__ == "__main__":
    main()

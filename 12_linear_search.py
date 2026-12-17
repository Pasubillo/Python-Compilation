def linear_search(items: list[int], target: int) -> int:
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1

def main():
    values = [14, 7, 22, 9, 31]
    target = 22
    result = linear_search(values, target)
    print(f"Found at index {result}" if result >= 0 else "Not found")

if __name__ == "__main__":
    main()

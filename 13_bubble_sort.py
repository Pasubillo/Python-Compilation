def bubble_sort(values: list[int]) -> list[int]:
    result = values.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result

def main():
    print(bubble_sort([5, 1, 4, 2, 8]))

if __name__ == "__main__":
    main()

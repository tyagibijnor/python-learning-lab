"""Common list and tuple operations with small, focused examples."""


def main():
    numbers = [3, 11, 1, 2, 3, 50, 5]
    print("Starting list:", numbers)

    numbers.append(4)       # Add one item at the end.
    numbers.insert(1, 10)   # Insert 10 at index 1.
    numbers.remove(2)       # Remove the first matching value.
    print("After append, insert, remove:", numbers)

    print("Index of first 3:", numbers.index(3))
    print("Number of 3s:", numbers.count(3))
    print("Number of items:", len(numbers))

    numbers.sort()           # Sorts this list in place.
    print("Sorted:", numbers)
    numbers.reverse()        # Reverses this list in place.
    print("Reversed:", numbers)
    removed_item = numbers.pop()  # Removes and returns the last item.
    print("Popped item:", removed_item)

    squares = [number ** 2 for number in numbers]
    print("Squares using list comprehension:", squares)
    for index, value in enumerate(numbers):
        print(f"Index {index}: {value}")

    pair = (1, 2, 3, 4)
    other_pair = (5, 6)
    print("Tuple:", pair)
    print("Tuple index of 3:", pair.index(3))
    print("Combined tuples:", pair + other_pair)
    print("Repeated tuple:", pair * 2)

    first, *middle, last = ("Alex", "apple", "mango", "cake")
    print("Unpacking:", first, middle, last)


if __name__ == "__main__":
    main()

"""Small examples of lambda, map(), filter(), and sorted()."""
from functools import reduce


def main():
    # A lambda is a short anonymous function. Use def for more complex logic.
    add = lambda first, second: first + second
    print("5 + 3:", add(5, 3))

    numbers = [1, 2, 3, 4, 5, 6]
    squares = list(map(lambda number: number ** 2, numbers))
    even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
    product = reduce(lambda first, second: first * second, numbers, 1)
    print("Squares with map:", squares)
    print("Even numbers with filter:", even_numbers)
    print("Product with reduce:", product)

    students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
    print("Students by grade:", sorted(students, key=lambda student: student[1], reverse=True))

    names = ["navneet", "ajay", "kamal", "romio"]
    upper_names = list(map(str.upper, names))
    print("Uppercase names:", upper_names)


if __name__ == "__main__":
    main()

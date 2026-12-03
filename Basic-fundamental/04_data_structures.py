"""A quick introduction to Python's main built-in data structures."""


def main():
    numbers_list = [1, 2, 3, 3]       # Ordered, changeable, allows duplicates.
    numbers_tuple = (1, 2, 3, 3)      # Ordered, not changeable, allows duplicates.
    numbers_set = {1, 2, 3, 3}        # Unique values; sets do not support indexing.
    person = {"name": "Alex", "age": 30}  # Key-value pairs; keys are unique.
    message = "Hello, Python!"        # Strings are ordered and immutable.

    print("List:", numbers_list)
    print("Tuple:", numbers_tuple)
    print("Set (duplicate removed):", numbers_set)
    print("Dictionary:", person)
    print("String:", message)

    print("First two list items:", numbers_list[:2])
    print("Last list item:", numbers_list[-1])
    numbers_list[0] = 10
    print("List after changing index 0:", numbers_list)

    # Tuples and strings cannot be changed item-by-item.
    print("First five characters:", message[:5])
    print("Combined string:", message + " Learn every day.")
    print(f"Name: {person['name']}; age: {person['age']}")


if __name__ == "__main__":
    main()

"""Dictionary basics: access, update, iteration, and comprehensions."""


def main():
    definitions = {
        "python": "A general-purpose programming language.",
        "algorithm": "A step-by-step method for solving a problem.",
        "function": "Reusable code that performs a task.",
    }

    print("Dictionary:", definitions)
    print("Keys:", definitions.keys())
    print("Values:", definitions.values())
    print("Key-value pairs:", definitions.items())
    print("Python definition:", definitions.get("python"))
    print("Missing key safely:", definitions.get("database", "Not found"))

    definitions["variable"] = "A named reference to a value."  # Add a key.
    definitions["python"] = "A popular programming language."  # Update a value.
    for word, meaning in definitions.items():
        print(f"{word}: {meaning}")

    squares = {number: number ** 2 for number in range(1, 6)}
    print("Squares dictionary:", squares)

    nested_data = {"employee": {"name": "Alex", "department": "Engineering"}}
    print("Nested value:", nested_data["employee"]["name"])

    fruit_data = {"fruits": ["apple", "banana"], "colors": ["red", "green"]}
    print("List stored in a dictionary:", fruit_data["fruits"])


if __name__ == "__main__":
    main()

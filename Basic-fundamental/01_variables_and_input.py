"""Beginner examples: variables, input, type conversion, and f-strings."""


def main():
    # input() always returns text (str), even when the user types a number.
    name = input("Enter your name: ").strip()
    print(f"Hello, {name}!")

    age_text = input("Enter your age: ").strip()
    current_year_text = input("Enter the current year: ").strip()

    try:
        age = int(age_text)
        current_year = int(current_year_text)
        if age < 0 or current_year <= 0:
            print("Age must not be negative and year must be positive.")
            return
    except ValueError:
        print("Please enter whole numbers for age and year.")
        return

    # This is an estimate because the birthday may not have happened yet.
    birth_year = current_year - age
    print(f"You are {age} years old. Your estimated birth year is {birth_year}.")


if __name__ == "__main__":
    main()

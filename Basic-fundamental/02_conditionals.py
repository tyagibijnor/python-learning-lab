"""Examples of if, elif, else, logical operators, and a simple calculator."""


def is_leap_year(year):
    """Return True when year follows the Gregorian leap-year rules."""
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def calculate(first_number, operator, second_number):
    """Perform one basic arithmetic operation; reject unknown operators."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError("Choose one of: +, -, *, /.")


def main():
    age = 18
    if age >= 18:
        print("Adult")
    else:
        print("Minor")

    score = 85
    if score >= 80:
        print("Grade: A")
    elif score >= 70:
        print("Grade: B")
    elif score >= 60:
        print("Grade: C")
    else:
        print("Failed")

    temperature = 25
    if 20 < temperature < 30:  # Chained comparison: both conditions must be true.
        print("The weather is pleasant.")
    elif temperature >= 30:
        print("It is hot.")
    else:
        print("It is cold.")

    print("Is 2028 a leap year?", is_leap_year(2028))
    print("10 / 2 =", calculate(10, "/", 2))


if __name__ == "__main__":
    main()

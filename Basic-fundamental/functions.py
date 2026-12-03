"""Function fundamentals: parameters, return values, and argument types."""


def greet(name):
    """Return a greeting for name."""
    return f"Hello, {name}!"


def add(first_number, second_number=5):
    """Return the sum; second_number defaults to 5."""
    return first_number + second_number


def multiply_all(*numbers):
    """Multiply any number of positional arguments."""
    result = 1
    for number in numbers:
        result *= number
    return result


def divide_and_remainder(dividend, divisor):
    """Return quotient and remainder as a tuple."""
    if divisor == 0:
        raise ZeroDivisionError("Divisor cannot be zero.")
    return dividend // divisor, dividend % divisor


def display_information(**details):
    """Accept and display any number of keyword arguments."""
    for key, value in details.items():
        print(f"{key}: {value}")


def factorial(number):
    """Calculate factorial iteratively for a non-negative integer."""
    if not isinstance(number, int) or isinstance(number, bool) or number < 0:
        raise ValueError("number must be a non-negative integer")
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def main():
    print(greet("Alex"))
    print("Default argument:", add(10))
    print("*args:", multiply_all(2, 3, 4))
    quotient, remainder = divide_and_remainder(10, 3)
    print(f"Quotient: {quotient}; remainder: {remainder}")
    display_information(name="Alex", role="Learner")
    print("Factorial of 5:", factorial(5))


if __name__ == "__main__":
    main()

"""Beginner practice: shopping cart total, palindrome, and password checks."""


def calculate_cart_total(cart_items):
    """Return total cost; each item needs price and quantity values."""
    total = 0
    for item in cart_items:
        price = item["price"]
        quantity = item["quantity"]
        if price < 0 or quantity < 0:
            raise ValueError("Price and quantity cannot be negative.")
        total += price * quantity
    return total


def is_palindrome(text):
    """Check text from both directions, ignoring spaces and punctuation."""
    cleaned_text = "".join(character.lower() for character in text if character.isalnum())
    return cleaned_text == cleaned_text[::-1]


def is_valid_password(password):
    """Example rule: 8+ chars, uppercase, lowercase, digit, and special char."""
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/"
    return (
        len(password) >= 8
        and any(character.isupper() for character in password)
        and any(character.islower() for character in password)
        and any(character.isdigit() for character in password)
        and any(character in special_characters for character in password)
    )


def main():
    cart = [
        {"name": "Apple", "price": 5, "quantity": 4},
        {"name": "Banana", "price": 3, "quantity": 6},
        {"name": "Orange", "price": 8, "quantity": 3},
    ]
    print("Shopping cart total:", calculate_cart_total(cart))
    print("Palindrome check:", is_palindrome("A man, a plan, a canal: Panama"))
    print("Password check:", is_valid_password("Password123!"))


if __name__ == "__main__":
    main()

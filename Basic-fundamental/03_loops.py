"""For loops, while loops, range(), break, continue, and loop-else."""


def main():
    print("For loop with range:")
    for number in range(5):  # 0, 1, 2, 3, 4; the stop value is excluded.
        print(number)

    print("\nLoop through a list:")
    fruits = ["apple", "banana", "cherry"]
    for fruit in fruits:
        print(fruit)

    print("\nWhile loop:")
    count = 0
    while count < 3:
        print(count)
        count += 1  # Update the condition variable to avoid an infinite loop.

    print("\nBreak skips the rest of the loop:")
    for number in range(5):
        if number == 3:
            break
        print(number)

    print("\nContinue skips only the current iteration:")
    for number in range(5):
        if number == 2:
            continue
        print(number)

    print("\nLoop else runs when the loop finishes without break:")
    for number in range(3):
        print(number)
    else:
        print("Loop completed normally.")

    print("\nNested loops:")
    for row in range(2):
        for column in range(3):
            print(f"row={row}, column={column}")


if __name__ == "__main__":
    main()

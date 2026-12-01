## Task 2
from pathlib import Path

filepath = Path(__file__).with_name("output.txt")
try:
    with open(filepath, "w") as file:
        input_data = input("Enter text to write to the file: ")
        file.write(input_data + "\n")
        print(f"Data successfully written to {filepath}.")
    with open(filepath, "a") as file:
        input_data = input("Enter additional text to append: ")
        file.write(input_data + "\n")
        print(f"Data successfully appended.")
    with open(filepath, "r") as file:
        content = file.read()
except Exception as e:
    print(f"Error: An exception occurred: {e}")
else:
    print(f"Final content of {filepath}:")
    print(content)

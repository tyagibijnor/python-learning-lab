"""File handling with pathlib and with-statements (files close automatically)."""
from pathlib import Path

DATA_DIRECTORY = Path(__file__).parent / "data"
EXAMPLE_FILE = DATA_DIRECTORY / "example.txt"
FRUITS_FILE = DATA_DIRECTORY / "fruits.txt"
PERSON_FILE = DATA_DIRECTORY / "person.txt"


def main():
    DATA_DIRECTORY.mkdir(exist_ok=True)

    # Write mode (w) creates a file or replaces its existing contents.
    EXAMPLE_FILE.write_text(
        "Hello, this is a Python file-handling example.\n"
        "We are learning to read and write text files.\n",
        encoding="utf-8",
    )

    # Append mode (a) adds content at the end without deleting existing text.
    with EXAMPLE_FILE.open("a", encoding="utf-8") as file:
        file.write("This line was appended.\n")

    # Read mode (r) reads the complete text from the file.
    content = EXAMPLE_FILE.read_text(encoding="utf-8")
    print("File content:")
    print(content)

    words = content.split()
    print("Word count:", len(words))
    print("Words:", words)

    fruits = ["apple", "banana", "cherry", "date"]
    FRUITS_FILE.write_text("\n".join(fruits) + "\n", encoding="utf-8")
    fruit_list = FRUITS_FILE.read_text(encoding="utf-8").splitlines()
    print("Fruits read from file:", fruit_list)

    # This simple text format is for demonstration; JSON is better for
    # storing structured data reliably in real projects.
    person = {"name": "Alice", "age": "30", "city": "New York"}
    with PERSON_FILE.open("w", encoding="utf-8") as file:
        for key, value in person.items():
            file.write(f"{key}: {value}\n")

    person_data = {}
    with PERSON_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            key, value = line.rstrip("\n").split(": ", maxsplit=1)
            person_data[key] = value
    print("Person data read from file:", person_data)

    print("Character count per line:")
    with EXAMPLE_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            print(f"Line {line_number}: {len(line.rstrip())} characters")


if __name__ == "__main__":
    main()

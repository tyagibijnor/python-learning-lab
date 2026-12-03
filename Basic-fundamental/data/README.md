# Sample Data Files

This folder contains text files used by `09_file_handling.py` to demonstrate Python file-handling operations.

## Files

- `example.txt` – Demonstrates writing, appending, reading, word counting, and character counting.
- `fruits.txt` – Demonstrates writing a Python list to a text file and reading it back.
- `person.txt` – Demonstrates storing and reading dictionary data using a simple text format.

## Important Notes

- The script locates this folder relative to its own file using `pathlib.Path`.
- Running the script creates the directory if it does not exist.
- Existing file contents may be overwritten because the script uses write mode (`w`).
- The `example.txt` file also receives additional content through append mode (`a`).
- These files are learning examples, not production data storage formats.

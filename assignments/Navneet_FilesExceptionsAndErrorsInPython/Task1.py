## Assignment for Files, Exceptions and Errors in Python
from pathlib import Path

filepath = Path(__file__).with_name("sample.txt")
## testing for exist file
try:
    file = open(filepath, "r")
    content = file.read()
    file.close()

except FileNotFoundError:
    print(f"Error: The file ({filepath}) was not found.")
else:
    print("Reading File Content:")
    count = 1
    for line in content.splitlines():
        print(f"Line {count} : {line.strip()}")
        count += 1
finally:
    print("Execution completed.")


## testing for non exist file
filepath = Path(__file__).with_name("no_sample.txt")
try:
    with open(filepath, "r") as file:
        content = file.read()
except FileNotFoundError:
    print(f"Error: The file ({filepath}) was not found.")
else:
    print("Reading File Content:")

    count = 1
    for line in content.splitlines():
        print(f"Line {count} : {line.strip()}")
        count += 1
finally:
    print("Execution completed for with statement.")

## Task 2: Write and Append Data to a File

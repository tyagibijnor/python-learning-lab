## testing with try exception

filepath = "testing.txt"

try:
    with open(filepath, 'rt') as file:
        content = file.read()
except Exception as e:
    print(f"An error occurred while reading the file: {e}")
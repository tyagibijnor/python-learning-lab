## testing with try exception

filepath = "test.txt"

with open(filepath, 'rt') as file:
    try:
        content = file.read()
        print("File content:")
        print(content)
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
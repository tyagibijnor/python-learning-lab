from pathlib import Path

## testing if file exists or not
filepath = Path(__file__).with_name("sample.txt")

try:
    fh =open(filepath, 'rt')
    content = fh.read()
    fh.close()
except Exception as e:
    print(f"An error occurred while reading the file: {e}")
else:
    print(content)
finally:
    print("Execution completed.")

## testing with with 
filepath = Path(__file__).with_name("no_sample.txt")
try:
    with open(filepath, 'rt') as fh:
        content = fh.read()
except Exception as e:
    print(f"An error occurred while reading the file: {e}")
else:
    print(content)
finally:
    print("Execution completed for with statement.")


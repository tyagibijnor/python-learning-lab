import re

message = (
    "This is a python version 3.12 and other previous versions are 3.10, 3.11, 3.12"
)

if re.search("13", message):
    print("Found")
else:
    print("Not Found")

# Expected output : Not Found

if re.search("python", message):
    print("Found")
else:
    print("Not Found")

# Expected output : Found

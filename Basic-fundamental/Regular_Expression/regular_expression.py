message = "This is a python version 3.12 and we have also worked on 3.0 and older version"
print("python" in message)
# Expected output : True
print("3.12" in message)
# Expected output : True
print("5" in message)
# Expected output : False
import re
if re.search("13",message):
    print("Found")
else:
    print("Not Found")

# Expected output : Not Found

if re.search("python",message):
    print("Found")
else:
    print("Not Found")

# Expected output : Found

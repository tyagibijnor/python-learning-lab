import re

## Expected output : Not Matched
if re.search("[0-9][0-9]", "Hello Python"):
    print("Matched")
else:
    print("Not Matched")

## Expected output : Not Matched

if re.search("[0-9][0-9]", "Hello Sam your house number is 214/A"):
    print("Matched")
else:
    print("Not Matched")

## Expected output : Matched

# For . mean that to check any character expect new line
if re.search("[0-9].[0-9]", "Hello Sam your house number is 214/A"):
    print("Matched")
else:
    print("Not Matched")

## Expected output : Matched

rv_object = re.search("[0-9].[0-9]", "Hi Python, the your current version is 3.14")
print(rv_object)
## Expected output : <re.Match object; span=(39, 42), match='3.1'>
rv_object = re.search("[0-9].[0-9][0-9]", "Hi Sam, the your house number is 2511/A")
print(rv_object)
## Expected output : <re.Match object; span=(33, 37), match='2511'>

## as per . metachar rule
rv_object = re.search("[0-9][.][0-9][0-9]", "Hi Sam, the your house number is 2511/A")
print(rv_object)
## Expected output : None

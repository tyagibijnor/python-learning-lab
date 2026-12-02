message = r"pyhton is a programming Language"
print(message)
## pyhton is a programming Language

stmt = "pyhton is a programming Language"
print(stmt)
##  pyhton is a programming Language

ptn = "test\new"
print(ptn)
## using r --- Row String to skip slash here

ptn = r"test\new"
print(ptn)

## using r --- Row String to skip slash and print as it
import re

if re.search(ptn, stmt):
    print("found")
else:
    print("not found")

pat = r"[A-Z][a-z]"
print(re.search(pat, "Heloo team"))
pat = r"[A-Z][a-z][0-9]"
print(re.search(pat, "Heloo team"))
## Expected None

print(re.search(pat, "eloo Team"))
## Expected None

pat = r"[A-Z][a-z][0-9]"
print(re.search(pat, "eloo T12 Tes4545 "))
## Expected None

print(re.search(pat, "eloo T12 Tes4545 Te121"))
## <re.Match object; span=(17, 20), match='Te1'>
## \d check 1 digit

pat = r"[A-Z][a-z]\d"
print(re.search(pat, "eloo T12 Tes4545 Te121"))
## <re.Match object; span=(17, 20), match='Te1'>

pat = r"[A-Z][a-z][a-z]\d"
print(re.search(pat, "eloo T12 Tes4545 Te121"))
## <re.Match object; span=(9, 13), match='Tes4'>

pat = r"[A-Z][a-z][a-z][A-Z]\d"
print(re.search(pat, "eloo T12 Tes4545 Te121"))
None


## \d check 1 digit character as this is similar to [0-9]
## \D check and non digit character
pat = r"[A-Z][a-z][a-z][A-Z]\D"
print(re.search(pat, "eloo T12 Tes4545 Te121"))
##None

print(re.search(pat, "eloo T12 Tes4545 TeaD121 NavN1 NavN$"))
## <re.Match object; span=(31, 36), match='NavN$'>

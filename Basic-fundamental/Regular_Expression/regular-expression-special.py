import re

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
## None


## \d check 1 digit character as this is similar to [0-9]
## \D check and non digit character
pat = r"[A-Z][a-z][a-z][A-Z]\D"
print(re.search(pat, "eloo T12 Tes4545 Te121"))
##None

print(re.search(pat, "eloo T12 Tes4545 TeaD121 NavN1 NavN$"))
## <re.Match object; span=(31, 36), match='NavN$'>

print(re.search(r"[A-Z]", "Hi I am learning Python"))
## <re.Match object; span=(0, 1), match='H'>
print(re.search(r"\d[A-Z]", "Hi I am learning Python"))
print(re.search(r"\d[A-Z]", "Hi I am learning Python 3.12"))
print(re.search(r"\d[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(27, 29), match='2V'>
print(re.search(r"\D[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(2, 4), match=' I'>
print(re.search(r"\s[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(2, 4), match=' I'>
print(re.search(r"\S[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(27, 29), match='2V'>

# \w mathces - [a-z][A-Z][0-9],_
print(re.search(r"\w[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(27, 29), match='2V'>
print(re.search(r"\s[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(2, 4), match=' I'>
print(re.search(r"\w[a-z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(0, 2), match='Hi'>
print(re.search(r"[.]\w[a-z]", "Hi I am learning Python 3.12V"))
print(re.search(r"[.]\w", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(25, 27), match='.1'>
print(re.search(r"[.]\w\w", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(25, 28), match='.12'>
print(re.search(r"[.]\w\w[A-Z]", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(25, 29), match='.12V'>
## <re.Match object; span=(25, 29), match='.12V'>

# \W match - opposite of \w
# \W match - opposite of \w - mathces any character expet of [A-Z][a-z][0-9] and _ underscore
print(re.search(r"[.]\W", "Hi I am learning Python 3.12V"))
print(re.search(r"\W", "Hi I am learning Python 3.12V"))
## <re.Match object; span=(2, 3), match=' '>
print(re.search(r"\w", "Hi I am learning Python 3.12V. _testing underscore"))
## <re.Match object; span=(0, 1), match='H'>
print(re.search(r"[S]\w", "Hi I am learning Python 3.12V. _testing underscore"))
print(re.search(r"\S\w", "Hi I am learning Python 3.12V. _testing underscore"))
## <re.Match object; span=(0, 2), match='Hi'>
print(re.search(r"\s\w", "Hi I am learning Python 3.12V. _testing underscore"))
## <re.Match object; span=(2, 4), match=' I'>
print(re.search(r"\_", "Hi I am learning Python 3.12V. _testing underscore"))
## <re.Match object; span=(31, 32), match='_'>

print(re.search(r"\_", "Hi I am learning Python 3.12V. _testing underscore"))
## <re.Match object; span=(31, 32), match='_'>
str_test = """Hi Sam,
We have started learning Generative AI,
And started Python 3.12Version"""
print(re.search(r"\W", str_test))
## <re.Match object; span=(2, 3), match=' '>
print(re.search(r"\W\s", str_test))
## <re.Match object; span=(6, 8), match=',\n'>
print(re.search(r"\W\s\s", str_test))
print(re.search(r"\W\s\S", str_test))
## <re.Match object; span=(6, 9), match=',\nW'>
print(re.search(r"\W\s\S[a-z]", str_test))
## <re.Match object; span=(6, 10), match=',\nWe'>

stmt = "we are learning regular expression module of python"
pattern = r"[a-z]\s"

pat = r"[a-z]\s"
stmt = "we are learning regular expression module of python"

print(re.search(pat, stmt))
## <re.Match object; span=(1, 3), match='e '>

pat = r"[a-z][a-z]\s"
print(re.search(pat, stmt))
## <re.Match object; span=(0, 3), match='we '>

stmt = "we are learning regular expression module of python. And we will learn more."
pat = r"[A-Z][a-z][a-z]\s"
print(re.search(pat, stmt))
## <re.Match object; span=(53, 57), match='And '>

pat = r"\D[a-z]\s"
print(re.search(pat, stmt))
## <re.Match object; span=(0, 3), match='we '>

stmt = "we are learning regular expression module of python. And we will learn more."
stmt = "we are learning regular expression module of python. And we will learn more."

stmt = "we are learning regular expression module of python.\n And we will learn more."
pat = r"[A-Z][a-z][a-z]\s"
print(re.search(pat, stmt))
## <re.Match object; span=(54, 58), match='And '>


stmt = """ we are learning regular expression module of python.\n And we will learn more.
And we will also learn upcoming versions 3.50"""
pat = r"\D\d[.]\D"
print(re.search(pat, stmt))
pat = r"\D\d[.]\d"
print(re.search(pat, stmt))
## <re.Match object; span=(119, 123), match=' 3.5'>

stmt = """ we are learning regular expression module of python.\n And we will learn more.
And we will also learn upcoming versions python3.50"""
pat = r"[a-z]\d[.]\d"
print(re.search(pat, stmt))
## <re.Match object; span=(125, 129), match='n3.5'>


stmt = """ we are learning regular expression module of python.\n And we will learn more.
And we will also learn upcoming versions python3.50"""
pat = r"\n"
print(re.search(pat, stmt))
## <re.Match object; span=(53, 54), match='\n'>

pat = r"\n[a-z]"
print(re.search(pat, stmt))

pat = r"\n[A-Z]"
print(re.search(pat, stmt))
## <re.Match object; span=(78, 80), match='\nA'>
pat = r"\n[A-Z]\D"
print(re.search(pat, stmt))
## <re.Match object; span=(78, 81), match='\nAn'>

## \S is opposite of \s. It match any character except space , \n and \t.
pat = r"\S[A-Z]"
print(re.search(pat, stmt))
stmt = """ we are learning regular expression module of python.\n And we will learn more. And we will also learn upcoming versions python3.50"""
pat = r"\s[A-Z]"
print(re.search(pat, stmt))
## <re.Match object; span=(54, 56), match=' A'>

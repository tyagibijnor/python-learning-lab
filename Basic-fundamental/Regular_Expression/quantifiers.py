import re

stmt = """This is pyhton version 3.13, and older
version was 3.10,3.11,3.12 and for GenAi Engineer the most
module which need to learn are NumPy, Pandas etc.
For Pyhton main IDE are pycharm, and vsCode."""

print(stmt)
pat = r"[A-Z]"
print(re.search(pat, stmt))
## <re.Match object; span=(0, 1), match='T'>

pat = r"[a-z]{4}"
print(re.search(pat, stmt))
## <re.Match object; span=(8, 12), match='pyht'>

pat = r"[A-Z][a-z]{5}"
print(re.search(pat, stmt))
## <re.Match object; span=(80, 86), match='Engine'>

stmt = """This is pyhton version 3.13, and older
version was 3.10,3.11,3.12 and for GenAi Engineer the most
module which need to learn are NumPy, Pandas etc.
For Pyhton main IDE are pycharm, and vsCode.
Test for repeat character AAAA bbbbb """

pat = r"[A-Z][a-z]{5}"
print(re.search(pat, stmt))
## <re.Match object; span=(80, 86), match='Engine'>

pat = r"[A-Z]+"
print(re.search(pat, stmt))
## <re.Match object; span=(0, 1), match='T'>

pat = r"[a-z]+"
print(re.search(pat, stmt))
## <re.Match object; span=(1, 4), match='his'>

## example for * reg ex
pat = r"[a-z]*"
print(re.search(pat, stmt))

## example for + reg ex
pat = r"[a-z]+"
print(re.search(pat, stmt))

## example for caret
pat = r"^[A-Z]"
print(re.search(pat, stmt))

st1 = "Python is a programming language."
pat = r"[a-z]{8}"
print(re.search(pat, st1))
## <re.Match object; span=(12, 20), match='programm'>

pat = r"^[a-z]{8}"
print(re.search(pat, st1))
##None

pat = r"^[a-z]"
print(re.search(pat, st1))
##None
pat = r"^[A-Z]"
print(re.search(pat, st1))
## <re.Match object; span=(0, 1), match='P'>

# $ match for end of the string
pat = r"[a-z]$"
print(re.search(pat, st1))
##None
pat = r"[a-z]{8}$"
print(re.search(pat, st1))
##None
st1 = "Python is a programming language"
pat = r"[a-z]{8}$"
print(re.search(pat, st1))
## <re.Match object; span=(24, 32), match='language'>

## group () , | or
email = "navneet@tyagi.com"
pat = r"[com]"
print(re.search(pat, email))
## <re.Match object; span=(14, 15), match='c'>

pat = r"(com)"
print(re.search(pat, email))
## <re.Match object; span=(14, 17), match='com'>

emails = "navneet@tyagi.com navneet@tyagi.edu"
pat = r"(edu|com)"
print(re.search(pat, email))
## <re.Match object; span=(14, 17), match='com'>

pat = r"(edu|con)"
print(re.search(pat, email))
## None
pat = r"(edu|com)"
print(re.search(pat, emails))
## <re.Match object; span=(14, 17), match='com'>
pat = r"(edu|cod)"
print(re.search(pat, emails))
## <re.Match object; span=(32, 35), match='edu'>

stmt = """I am learning regx in Python and current version is 3.13.
My test emails are navneet@tyagi.com and tyagi@navneet.edu.
And some mobile numbers for test are Sam:19587458547 Jay: 5874587895 """

pat = r"[A-Z][a-z]\w\s\d"
print(re.search(pat, stmt))
## None
pat = r"[A-Z][a-z]\w\S\d"
print(re.search(pat, stmt))
## <re.Match object; span=(155, 160), match='Sam:1'>

pat = r"\w\S\d"
print(re.search(pat, stmt))
## <re.Match object; span=(52, 55), match='3.1'>

## match
print(re.match(pat, stmt))
## None
pat = r"[A-Z][a-z]"
print(re.match(pat, stmt))
## None
pat = r"[A-Z][a-z]{5}"
print(re.match(pat, stmt))
## None

pat = r"[A-Z]\w"
print(re.match(pat, stmt))
## None
pat = r"\S[A-Z]\w"
print(re.match(pat, stmt))
## None
pat = r"\D[A-Z]\w"
print(re.match(pat, stmt))
## None
pat = r"\D[A-Z]\W"
print(re.match(pat, stmt))
## None
pat = r"\D\w"
print(re.match(pat, stmt))
## None
pat = r"\D\W"
print(re.match(pat, stmt))
## <re.Match object; span=(0, 2), match='I '>

pat = r"\D\W[a-z]"
print(re.match(pat, stmt))
## <re.Match object; span=(0, 3), match='I a'>

pat = r"[A-Z][a-z]\w\S\d"
print(re.match(pat, stmt))
## None

pat = r"(navneet@tyagi.com)"
print(re.search(pat, stmt))

"""
Feature	               : re.match()	                || re.search()
Starting position	   : Beginning of string only   || Anywhere in string
Stops at first match   :	Yes	                    || Yes
Returns Match object   :	Yes	                    || Yes
Returns None	       : If beginning doesn't match || If no match exists
Searches entire string :	No	                    || Yes
"""

##findall
mobiles = "Sam-1234567890, Tom-0987654321, John-9513574589"
pat = r"\d{10}"
print(re.search(pat, mobiles))
##<re.Match object; span=(4, 14), match='1234567890'>

print(re.findall(pat, mobiles))
##['1234567890', '0987654321', '9513574589']

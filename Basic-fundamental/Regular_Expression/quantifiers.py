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
mobiles = "Sam-1234567890, Tom-0987654321, John-9513574589 , Kat-5485796"
pat = r"\d{10}"
print(re.search(pat, mobiles))
##<re.Match object; span=(4, 14), match='1234567890'>

print(re.findall(pat, mobiles))
##['1234567890', '0987654321', '9513574589']
## for all using +


print(re.findall(pat, mobiles))
##['1234567890', '0987654321', '9513574589']
## for all using +
pat = r"\d+"
print(re.findall(pat, mobiles))
##['1234567890', '0987654321', '9513574589', '5485796']


dumpdata = "Sam-1231231 Tom-12341234, John-123451234 , Kat-1236549871, Dilip-123652145639854, Gopal-8598574854785965, Don-852852852852852852"
pattern = r"\s"
print(re.findall(pattern, dumpdata))
##[' ', ' ', ' ', ' ', ' ', ' ', ' ']

pattern = r"\S"
print(re.findall(pattern, dumpdata))
##['S', 'a', 'm', '-', '1', '2', '3', '1', '2', '3', '1', 'T', 'o', 'm', '-', '1', '2', '3', '4', '1', '2', '3', '4', ',', 'J', 'o', 'h', 'n', '-', '1', '2', '3', '4', '5', '1', '2', '3', '4', ',', 'K', 'a', 't', '-', '1', '2', '3', '6', '5', '4', '9', '8', '7', '1', ',', 'D', 'i', 'l',(' ',), (' ',), (' ',), (' ',), (' ',), (' ',), (' ',)]
pattern = r"[a-z]\D\d"
print(re.findall(pattern, dumpdata))
##['m-1', 'm-1', 'n-1', 't-1', 'p-1', 'l-8', 'n-8']
pattern = r"[a-z]+\D\d"
print(re.findall(pattern, dumpdata))
##['am-1', 'om-1', 'ohn-1', 'at-1', 'ilip-1', 'opal-8', 'on-8']
pattern = r"[A-Z][a-z]+\D\d"
print(re.findall(pattern, dumpdata))
##['Sam-1', 'Tom-1', 'John-1', 'Kat-1', 'Dilip-1', 'Gopal-8', 'Don-8']
pattern = r"[A-Z][a-z]+\D\d+"
print(re.findall(pattern, dumpdata))
##['Sam-1231231', 'Tom-12341234', 'John-123451234', 'Kat-1236549871', 'Dilip-123652145639854', 'Gopal-8598574854785965', 'Don-852852852852852852']
##['Sam-1', 'Tom-1', 'John-1', 'Kat-1', 'Dilip-1', 'Gopal-8', 'Don-8']
##['Sam-1', 'Tom-1', 'John-1', 'Kat-1', 'Dilip-1', 'Gopal-8', 'Don-8']
pattern = r"[A-Z][a-z]+\D\d{7,}"
print(re.findall(pattern, dumpdata))
##['Sam-1231231', 'Tom-12341234', 'John-123451234', 'Kat-1236549871', 'Dilip-123652145639854', 'Gopal-8598574854785965', 'Don-852852852852852852']

pattern = r"[A-Z][a-z]+\D\d{7,8}"
print(re.findall(pattern, dumpdata))
##['Sam-1231231', 'Tom-12341234', 'John-12345123', 'Kat-12365498', 'Dilip-12365214', 'Gopal-85985748', 'Don-85285285']

pattern = r"[A-Z][a-z]+\D\d{7,}"
print(re.findall(pattern, dumpdata))
##['Sam-1231231', 'Tom-12341234', 'John-123451234', 'Kat-1236549871', 'Dilip-123652145639854', 'Gopal-8598574854785965', 'Don-852852852852852852']
pattern = r"[A-Z][a-z]+\D\d{7,8}\b"
print(re.findall(pattern, dumpdata))
##['Sam-1231231', 'Tom-12341234']

## finditer
print(re.finditer(pattern, dumpdata))
##<callable_iterator object at 0x712910d71a80>

print(re.finditer(pattern, dumpdata))
##<callable_iterator object at 0x71290de39e40>
match_iter = re.finditer(pattern, dumpdata)
for match in match_iter:
    print(match)

##<re.Match object; span=(0, 11), match='Sam-1231231'>
##<re.Match object; span=(12, 24), match='Tom-12341234'>

## sub()
days = "Sunday Monday Tuesday Tuesday"
pat = "Friday"
rep = "Friday"
pat = "Monday"

print(days)
##Sunday Monday Tuesday Tuesday
print(re.sub(pat, rep, days))
##Sunday Friday Tuesday Tuesday
pat = "Friday"
rep = "Monday"
print(re.sub(pat, rep, days))
##Sunday Monday Tuesday Tuesday
print(re.sub("Tuesday", "Sunday", days, count=1))
##Sunday Monday Sunday Tuesday


## flag IGNORECASE
message = (
    "We are learning re. using re to understand more about in build function of re "
)
print(message)
##We are learning re. using re to understand more about in build function of re
print(re.sub("re", "Regular Expression", message))
##We aRegular Expression learning Regular Expression. using Regular Expression to understand moRegular Expression about in build function of Regular Expression

print(re.sub(r"\bre\b", "Regular Expression", message))
##We are learning Regular Expression. using Regular Expression to understand more about in build function of Regular Expression

## \b for boundries

message = (
    "We are learning re. using RE to understand more about in build function of re "
)
print(re.sub(r"\bre\b", "Regular Expression", message))
##We are learning Regular Expression. using RE to understand more about in build function of Regular Expression

## IGNORECASE
print(re.sub(r"\bre\b", "Regular Expression", message, flags=re.IGNORECASE))
##We are learning Regular Expression. using Regular Expression to understand more about in build function of Regular Expression

## compile() to optimize time

phone = "+91-123121212 +98-52845845 +93-87475875"
print(phone)
##+91-123121212 +98-52845845 +93-87475875

pat = r"[+-]"
print(re.findall(pat, phone))
##['+', '-', '+', '-', '+', '-']

rep = ""
print(re.sub(pat, rep, phone))
##91123121212 9852845845 9387475875

phone = re.sub(pat, rep, phone)
print(phone)
##91123121212 9852845845 9387475875

pat = r"\d{10}"
print(re.findall(pat, phone))
##['9112312121', '9852845845', '9387475875']

pat_compile = re.compile(pat)
print(re.findall(pat_compile, phone))
##['9112312121', '9852845845', '9387475875']

print(pat_compile)
##re.compile('\\d{10}')
print(type(pat_compile))
##<class 're.Pattern'>
print(re.findall(pat_compile, phone))
##['9112312121', '9852845845', '9387475875']

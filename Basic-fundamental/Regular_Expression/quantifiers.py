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

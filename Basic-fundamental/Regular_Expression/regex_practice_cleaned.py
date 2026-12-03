"""
Python Regular Expressions (re) - Beginner Practice
===================================================

This file contains simple experiments with:
- Character classes
- Quantifiers: *, +, and {n}
- Start (^) and end ($) anchors
- Groups and alternation (|)
- re.match(), re.search(), and re.findall()

Run this file with:
    python regex_practice.py
"""

import re


# ---------------------------------------------------------------------
# 1. Character classes and basic matching
# ---------------------------------------------------------------------

stmt = """This is Python version 3.13, and older
version was 3.10, 3.11, 3.12. For a GenAI Engineer, useful
modules to learn include NumPy and Pandas.
Popular Python IDEs include PyCharm and VS Code."""

print("\n1. Character classes")

# [A-Z] matches one uppercase English letter.
pattern = r"[A-Z]"
print(re.search(pattern, stmt))  # First uppercase letter: T

# [a-z]{4} matches exactly four lowercase letters in a row.
pattern = r"[a-z]{4}"
print(re.search(pattern, stmt))  # Matches "ytho" inside "Python".

# [A-Z][a-z]{5} matches one uppercase letter followed by
# exactly five lowercase letters.
pattern = r"[A-Z][a-z]{5}"
print(re.search(pattern, stmt))  # Example match: Python


# ---------------------------------------------------------------------
# 2. Quantifiers: * and +
# ---------------------------------------------------------------------

print("\n2. Quantifiers")

# Add repeated characters to practise matching.
repeat_text = "Test for repeated characters: AAAA bbbbb"

# [A-Z]+ matches one or more uppercase letters in a row.
pattern = r"[A-Z]+"
print(re.search(pattern, repeat_text))  # Matches the first uppercase letter: T.

# [a-z]+ matches one or more lowercase letters in a row.
pattern = r"[a-z]+"
print(re.search(pattern, repeat_text))  # est

# [a-z]* matches zero or more lowercase letters.
# It can match an empty string, so the first match may be empty.
pattern = r"[a-z]*"
print(re.search(pattern, repeat_text))

# To require at least one lowercase letter, use + instead of *.
pattern = r"[a-z]+"
print(re.search(pattern, repeat_text))


# ---------------------------------------------------------------------
# 3. Start (^) and end ($) anchors
# ---------------------------------------------------------------------

print("\n3. Start and end anchors")

# ^ means the beginning of the string.
pattern = r"^[A-Z]"
print(re.search(pattern, stmt))  # Matches T at the beginning.

text = "Python is a programming language."

# This pattern looks for eight lowercase letters anywhere.
pattern = r"[a-z]{8}"
print(re.search(pattern, text))  # Matches "programm".

# ^ requires the eight lowercase letters to be at the beginning.
pattern = r"^[a-z]{8}"
print(re.search(pattern, text))  # None: the string starts with P.

pattern = r"^[a-z]"
print(re.search(pattern, text))  # None: the first character is uppercase.

pattern = r"^[A-Z]"
print(re.search(pattern, text))  # Matches P.

# $ means the end of the string.
# This text ends with a period, so [a-z]$ does not match.
pattern = r"[a-z]$"
print(re.search(pattern, text))  # None

pattern = r"[a-z]{8}$"
print(re.search(pattern, text))  # None: the string ends with a period.

text = "Python is a programming language"
pattern = r"[a-z]{8}$"
print(re.search(pattern, text))  # Matches "language".


# ---------------------------------------------------------------------
# 4. Groups ( ) and alternation (|)
# ---------------------------------------------------------------------

print("\n4. Groups and alternation")

email = "navneet@tyagi.com"

# [com] is a character class. It matches ONE character:
# either c, o, or m. It does not match the word "com".
pattern = r"[com]"
print(re.search(pattern, email))  # Matches "c".

# (com) groups the literal characters c, o, and m together.
pattern = r"(com)"
print(re.search(pattern, email))  # Matches "com".

emails = "navneet@tyagi.com navneet@tyagi.edu"

# | means OR. This finds either "edu" or "com".
pattern = r"(edu|com)"
print(re.search(pattern, emails))  # Finds the first alternative present: com.

pattern = r"(edu|con)"
print(re.search(pattern, email))  # None: neither edu nor con is present.

pattern = r"(edu|com)"
print(re.search(pattern, emails))  # Matches com, its first occurrence.

pattern = r"(edu|cod)"
print(re.search(pattern, emails))  # Matches edu; cod is not present.


# ---------------------------------------------------------------------
# 5. re.search() and re.match()
# ---------------------------------------------------------------------

print("\n5. re.search() and re.match()")

statement = """I am learning regex in Python and the current version is 3.13.
My test emails are navneet@tyagi.com and tyagi@navneet.edu.
Some test mobile numbers are Sam:19587458547 and Jay:5874587895."""

# re.search() scans the string and returns the first match it finds.
pattern = r"[A-Z][a-z]\w\s\d"
print(re.search(pattern, statement))  # None: no matching five-character sequence.

pattern = r"[A-Z][a-z]\w\S\d"
print(re.search(pattern, statement))  # Matches "Sam:1".

pattern = r"\w\S\d"
print(re.search(pattern, statement))  # Matches "3.1".

# re.match() checks only from the beginning of the string.
pattern = r"\w\S\d"
print(re.match(pattern, statement))  # None: the beginning does not match.

pattern = r"[A-Z][a-z]"
print(re.match(pattern, statement))  # None: I is followed by a space.

pattern = r"[A-Z][a-z]{5}"
print(re.match(pattern, statement))  # None: the beginning does not match.

pattern = r"[A-Z]\w"
print(re.match(pattern, statement))  # None: I is followed by a space.

pattern = r"\S[A-Z]\w"
print(re.match(pattern, statement))  # None.

pattern = r"\D[A-Z]\w"
print(re.match(pattern, statement))  # None.

pattern = r"\D[A-Z]\W"
print(re.match(pattern, statement))  # None.

pattern = r"\D\w"
print(re.match(pattern, statement))  # None: the second character is a space.

pattern = r"\D\W"
print(re.match(pattern, statement))  # Matches "I ".

pattern = r"\D\W[a-z]"
print(re.match(pattern, statement))  # Matches "I a".

pattern = r"[A-Z][a-z]\w\S\d"
print(re.match(pattern, statement))  # None: this sequence is not at the start.

# Escape the dot because . has a special meaning in regular expressions.
pattern = r"navneet@tyagi\.com"
print(re.search(pattern, statement))  # Finds navneet@tyagi.com.


# Quick comparison:
#
# Method          Starting position          Behaviour
# re.match()      Beginning of string        Checks only at the beginning
# re.search()     Anywhere in string         Finds the first match
# re.fullmatch()  Entire string              Requires the whole string to match


# ---------------------------------------------------------------------
# 6. re.findall() - find all matches
# ---------------------------------------------------------------------

print("\n6. re.findall()")

mobiles = "Sam-1234567890, Tom-0987654321, John-9513574589, Kat-5485796"

# re.search() returns only the first matching mobile number.
# \b marks a word boundary, helping us avoid matching 10 digits
# inside a longer digit sequence.
pattern = r"\b\d{10}\b"
print(re.search(pattern, mobiles))  # First 10-digit number.

# re.findall() returns all matching 10-digit numbers in a list.
print(re.findall(pattern, mobiles))

# \d+ matches one or more digits.
# This also finds the 7-digit number belonging to Kat.
pattern = r"\d+"
print(re.findall(pattern, mobiles))


# ---------------------------------------------------------------------
# 7. A few useful reminders
# ---------------------------------------------------------------------
#
# \d  -> a digit
# \D  -> a non-digit
# \w  -> a word character (letters, digits, underscore)
# \W  -> a non-word character
# \s  -> whitespace (space, tab, newline)
# \S  -> non-whitespace
# [A-Z] -> one uppercase English letter
# [a-z] -> one lowercase English letter
# {5} -> exactly five repetitions
# *    -> zero or more repetitions
# +    -> one or more repetitions
# ^    -> beginning of the string
# $    -> end of the string
# .    -> any character except newline by default
# \.   -> a literal dot
# (...) -> a group
# |    -> OR
#
# Learning note:
# re.search() and re.match() return a Match object or None.
# re.findall() returns a list of all non-overlapping matches.

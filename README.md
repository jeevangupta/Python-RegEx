# Python RegEx Tutorial

A comprehensive guide and quick-reference repository for mastering Regular Expressions (RegEx) in Python using the built-in re module. This documentation covers foundational concepts, essential functions, metacharacters, character sets, and optimization techniques for data cleaning, text manipulation, and pattern validation.


# Getting Started:

  1. Clone this repository
  2. Explore the content: This repository may contain code examples, explanations, or exercises to solidify your understanding.
  3. Practice: Feel free to experiment and create your own Python programs utilizing python while loop!


## Contributing

If you find any errors or have suggestions for improvements, please feel free to:

* Open an issue to report a bug or suggest an enhancement.
* Submit a pull request with your changes.

**Disclaimer: This repository is for educational purposes only.**

# What is a Regular Expression?
A Regular Expression (RegEx) is a special sequence of characters forming a search pattern. It allows you to efficiently find, match, extract, or replace text segments inside large bodies of unstructured string data.

* Common real-world engineering applications include:

* Data Validation: Formatting and checking strings like emails, phone numbers, or dates.

* Text Cleaning & NLP Preprocessing: Stripping punctuation, removing noise, or censoring specific word boundaries.

* Log Parsing & Scraping: Isolating system events, timestamps, or extracting structured data from unstructured configurations.

# Core re Module Functions
Python’s re module provides dedicated methods depending on whether you want to inspect a string locally, glob global occurrences, or perform modifications.

  - re.search()
  - re.match()
  - re.findall()
  - re.finditer()
  - re.split()
  - re.sub()

# Syntax Cheat Sheet

## Core Metacharacters
Metacharacters change how strings are evaluated by modifying structural logic:

* . (Dot) — Matches any single character except a newline (\n).

* ^ (Caret) — Anchors match to the start of the string.

* $ (Dollar) — Anchors match to the end of the string.

* | (OR Operator) — Matches either the expression to its left or its right (e.g., apple|banana).

* \ (Escape) — Cancels the special meaning of a metacharacter to treat it literally (e.g., \. matches a literal period).

## Quantifiers
Quantifiers dictate how many times a preceding token should repeat:

* \* — 0 or more times.

* \+ — 1 or more times.

* ? — 0 or 1 time (optional token).

* {n} — Exactly n times.

* {m,n} — At least m and at most n times.

## Special Sequences & Character Sets
- [a-zA-Z] — Character Set: Matches any single alphabet character.

- [^0-9] — Negated Set: Matches any single character except a digit.

- \d — Any decimal digit (equivalent to [0-9]).

- \D — Any non-digit character (equivalent to [^0-9]).

- \w — Any alphanumeric "word" character [a-zA-Z0-9_].

- \W — Any non-alphanumeric character.

- \s — Any whitespace character (spaces, tabs, newlines).

- \S — Any non-whitespace character.

- \b — Word boundary (finds matches specifically at the start or end of complete words).

import re

'''
Metacharacters are the building blocks of Regular Expressions (RegEx). 
They have special meanings and functions, allowing you to precisely define complex search patterns and manipulate strings. 
Understanding how to use these metacharacters effectively is crucial for mastering RegEx.
'''

#The Dot ‘.’
result = re.search(r'a.b', 'efg acf acb aeb')
print(result.group())  # Output: acb
print("\n")

#The Caret ‘^’
result = re.search(r'^Welcome', 'Welcome to RegEx Demo!')
print(result.group())  # Output: Welcome

print("\n")

#The Dollar Sign ‘$’
result = re.search(r'Demo!$', 'Welcome to RegEx Demo!')
print(result.group())  # Output: Demo!


#The Asterisk ‘*’
result = re.search(r'ca*t', 'eat caaat bat')
print(result.group())  # Output: caaat

#The Plus ‘+’
result = re.search(r'ca+t', 'eat ct caaat bat')
print(result.group())  # Output: caaat


# The Question Mark ‘?’
result = re.search(r'colou?r', 'colour')
print(result.group())  # Output: colour


#The Question Mark ‘?’
result = re.search(r'colou?r', 'seven colour of the rainbow')
print(result.group())  # Output: colour

print("\n")

#The Square Brackets []
result = re.findall(r'[aeiou]', 'Regular Expressions are powerful!')
print(result)  # Output: ['e', 'u', 'a', 'e', 'o', 'i', 'o', 'a', 'e', 'o', 'e', 'u']


#The Hyphen ‘-’ (Inside Square Brackets)
result = re.findall(r'[a-z]', 'Hello, World!')
print(result)  # Output: ['e', 'l', 'l', 'o', 'o', 'r', 'l', 'd']


#The Pipe |
result = re.search(r'apple|orange', 'I have an apple, mango, orange and banana')
print(result.group())  # Output: apple


#the Backslash \
result = re.search(r'\.', 'Here is a dot.')
print(result.group())  # Output: .


#Parentheses ()
result = re.search(r'(abc)+', 'aeb abcabc efg')
print(result.group())  # Output: abcabc


#The Curly Braces ‘{}’
result = re.search(r'a{2,3}', 'cacaaat')
print(result.group())  # Output: aaa

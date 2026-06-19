
import re

#\d - Digit
result = re.findall(r'\d', 'The year 2024 is just around the corner.')
print(result)  # Output: ['2', '0', '2', '4']


#\D - Non-Digit
result = re.findall(r'\D', 'Room 404, on the 4th floor.')
print(result)  # Output: ['R', 'o', 'o', 'm', ' ', ',', ' ', 'o', 'n', ' ', 't', 'h', 'e', ' ', 't', 'h', ' ', 'f', 'l', 'o', 'o', 'r', '.']


#\w - Word Character
result = re.findall(r'\w', 'Python_3 is fun!')
print(result)  # Output: ['P', 'y', 't', 'h', 'o', 'n', '_', '3', 'i', 's', 'f', 'u', 'n']


#\W - Non-Word Character
result = re.findall(r'\W', 'Hello, World!')
print(result)  # Output: [',', ' ', '!']


#\s - Whitespace Character
result = re.findall(r'\s', 'Python is fun.')
print(result)  # Output: [' ', ' ']


# \S - Non-Whitespace Character
result = re.findall(r'\S+', 'Python is fun.')
print(result)  # Output: ['Python', 'is', 'fun.']


#\b - Word Boundary
result = re.findall(r'\bPython\b', 'Python is a powerful language. I love Python!')
print(result)  # Output: ['Python', 'Python']


#\B - Non-Word Boundary
result = re.findall(r'\Bthon', 'Pythonathon is fun.')
print(result)  # Output: ['thon', 'thon']


#\A - Start of String
result = re.search(r'\APython', 'Python is fun.')
print(result.group())  # Output: Python


# \Z - End of String
result = re.search(r'fun\Z', 'Python is fun')
print(result.group())  # Output: fun


#\G - End of Last Match



#\n, \t, \r - Newline, Tab, Carriage Return
text = "Line1\nLine2\tTabbed"
newline_match = re.findall(r'\n', text)
tab_match = re.findall(r'\t', text)
print("Newlines:", newline_match)  # Output: ['\n']
print("Tabs:", tab_match)  # Output: ['\t']


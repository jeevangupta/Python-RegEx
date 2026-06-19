import re

'''In this example, \bin\b is used to find the word 'in' as a whole word, 
and findall() returns a list of all occurrences.'''

text = "The rain in Spain falls mainly in the plain."
result = re.findall(r'\bin\b', text)
print(result)  # Output: ['in', 'in', 'in']



'''
The search() function looks for the first occurrence of 'Spain' in the text and returns a match object. 
The match object contains information like the matched string and its position.
'''
text = "The rain in Spain."
result = re.search(r'Spain', text)
if result:
    print(f"Found '{result.group()}' at position {result.start()}")
else:
    print("Pattern not found.")



'''
The pattern ,\s* is used to split the string by commas followed by any number of spaces. 
split() returns a list of the separated words.
'''
text = "apple, orange, banana, mango"
result = re.split(r',\s*', text)
print(result)  # Output: ['apple', 'orange', 'banana', 'mango']



'''
The sub() function replaces all occurrences of 'cats' (case-insensitive) with 'dogs' in the string. 
The re.IGNORECASE flag ensures that both 'cats' and 'Cats' are replaced.
'''
text = "I love cats. Cats are great!"
result = re.sub(r'cats', 'dogs', text, flags=re.IGNORECASE)
print(result)  # Output: I love dogs. Dogs are great!



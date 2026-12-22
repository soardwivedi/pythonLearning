# Python - Format - Strings

# String Format
# As we learned in the Python Variables chapter, we cannot combine strings and numbers like this:

# Example

# age = 36
# #This will produce an error:
# txt = "My name is John, I am " + age
# print(txt)


# But we can combine strings and numbers by using f-strings or the format() method!

# F-Strings
# F-String was introduced in Python 3.6, and is now the preferred way of formatting strings.

# To specify a string as an f-string, simply put an f in front of the string literal, and add curly brackets {} as placeholders for variables and other operations.

# Example
# Create an f-string:

age = 36 
txt = f"My name is John, I am {age}"

print(txt)
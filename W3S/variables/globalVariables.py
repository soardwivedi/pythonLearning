# Global Variables
# Variables that are created outside of a function (as in all of the examples in the previous pages) are known as global variables.

# Global variables can be used by everyone, both inside of functions and outside.

# Create a variable outside of a function, and use it inside the function

# Create a variable outside of a function, and use it inside the function

x = "awesome"

def myFunc():
    print("Python is " + x)
    
myFunc()



# If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function. 
# The global variable with the same name will remain as it was, global and with the original value.

# Create a variable inside a function, with the same name as the global variable


x = "awasome."

def myFunc():
    x = "fantastic"
    print("Python is " + x)
    
myFunc();

print("Python is " + x)


# The global Keyword
# Normally, when you create a variable inside a function, that variable is local, and can only be used inside that function.
# To create a global variable inside a function, you can use the global keyword.

# If you use the global keyword, the variable belongs to the global scope:

def myFunction():
    global y 
    y = "mast"
    print("Python " + y + " language hai.")
myFunction()

print("Python is " + y + " language.")


# Also, use the global keyword if you want to change a global variable inside a function.
# 
# Example
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:

x = "awasome"

print("wow, its " + x)
 
def myFunction():
    global x
    x = "fantastic"
    print("Python is " + x) 
    
myFunction()

print("Python is " + x + " language.")



print('-----Display Function------')
def display():
    return "This is a Display function"
print(display())

print()

#--------------------------------------------------------------------

print('----Directly Printing Result------')
def add_numbers(x, y):
    result = x + y
    return result

print(add_numbers(5, 10))   # Function call

print()

#-----------------------------------------------------------------------

print('-----Returning Function to the variable----')

def add_numbers(x, y):
    result = x + y
    return result

sum_result = add_numbers(5, 15)   # Function call
print(sum_result)  # This will print "20"

print()

#-----------------------------------------------------------------------

print('-----Returning Function to the variable----')

def add_numbers(x, y):
    add = x + y
    sub = x-y
    return add, sub

x,y = add_numbers(5, 15)    # Function call
print(x,y)  # This will print "20,-10"

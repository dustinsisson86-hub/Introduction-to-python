#it is ablock of code which only runs when its called

# simple function with out parameters
def my_function():               # creates function
    print('this is my function') # runs function

    my_function()   # calls function

def other_function():
    print('this is my other function')
    other_function()

#functions with parameters
def print_full_name(fname,last_name):
    print(f'This name is:{fname} {last_name}')

ful_name = print_full_name('dustin','sisson') 

def full_name(fname, lname):
    return f'{fname} {lname}'

# stores return value into variable
name = full_name('Dustin', 'Sisson')
print(name)




#   MINI CHALLENGE
def subtraction(a, b):
    return a - b

# function to variable and pass two numbers
result = subtraction(37, 3)

print(result)
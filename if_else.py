#if- checks the condition
#elif checks other condition if other is false
# else runs if all are false

x=10
if x > 0:
    print('x is positive')
elif x == 0:
    print('x is zero')
else:
    print('x is negative')

    #short hand if statement - writing all in one line
    if x > 5: print('x is greater than 5')

    #short hand if else statement
    print('even')if x % 2 == 0 else print('odd')

    #nested if statement
    if x < 0:
        if x < 20:
            print('x is a positive number less than 20')

# combining conditions
age=18

if age >= 18 and age <= 21:
    print('you are between 18 and 21')

    

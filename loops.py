#while loops


count = 1

while count <= 5:
    print('count is: ', count)
    count += 1

print('--------------')

#using break to stop loop


count = 1

while count <= 10:  # loops until 10
    if count == 5:  # checks when count is 5
        print('break at 5')
        break       # exits loop early
    print(count)
    count += 1

    print('-------------')

#using continue to skip iteration

count = 0
while count < 5:
    count += 1
    if count == 3:
        continue
    print(count) # skips 3

    print('----------------')

#else with while
# the else block runs when condition becomes false

count = 1
while count < 3:
    print(count)
    count += 1
else:
    print('loop is finished')


    #for loops
    # its used for looping over a sequence

    # through a list

    fruits = ['apple','bananna','cherry']
    for fruit in fruits:
        print(fruit)
        print('-------------------')

        # loop through a string

        for letter in 'hello':
            print(letter)
            print('-------------')



    for x in range(5):
        print(x)
    print('----------------')
    # start
    for x in range(2,6):
        print(x)
        
      # step skips a number
    for x in range(0, 10, 2):
     print(x) 
     
     for x in range(3):
         print(x)
     else:
         print('loop is done')
         print('------------')

    for x in range(10):
        if x == 5:
            continue
        if x == 8:
            break
        print(x)




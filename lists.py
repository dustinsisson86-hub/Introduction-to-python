#Lists are used to store MULTIPLE items in a single variable

my_list = [10,20,30,40,50]
print(my_list)

mixed_list = [1,"apple",3.5,True]
print(mixed_list)

#Accessing list items by their index number
fruits = ["apple", "bannana","cherry"]
print(fruits[1])
print(fruits[0])

#use - to index
print(fruits[-1])

#modify the list
fruits[2] = 'mango'
print(fruits)

#adding to list
fruits.append('orange') #adds to end
print(fruits)

fruits.insert(1, 'kiwi')
print(fruits)

#removing items
fruits.remove('apple')
print(fruits)

fruits.pop()
print(fruits)

#check if item exists

if 'mango' in fruits:
    print('yes it is')

    #list length
    print(len(fruits))#amount in list


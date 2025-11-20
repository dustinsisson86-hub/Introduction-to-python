#tuples are just like lists
#BUT  tuples are imutable( you cant change them after creating)

my_tuple = ('apple','cherry','bananna')
print(my_tuple)

#accessing items
print(my_tuple[0])
print(my_tuple[2])

#check if item exists
if 'cherry' in my_tuple:
    print('yes it is')

#length of tuple
print(len(my_tuple))

#single item tuple
#must have a comma at the end to be recognized as a tuple

single=('apple')  #this is just a string
print(type(single))
correct=('apple',)  # this is a tuple
print(type(correct))

#nested tuple
tuple1=('a','b','c',)
tuple2=(1,2,3,)
combine=(tuple1,tuple2)
print(combine)

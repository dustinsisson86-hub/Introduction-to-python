# sets are unordered,unindexed and have no duplicates

fruits={'apple','bananna','cherry'}
print(fruits)

#no duplicates
fruits={'apple','bananna','apple'}
print(fruits)

#check if item exists
print('bananna' in fruits)

#add item
fruits.add('orange')
print(fruits)

#add multiple items
fruits.update(['kiwi','mango'])
print(fruits)

#remove items
fruits.remove('bananna')
print(fruits)

# use if not sure its in set and to discard
fruits.discard('papaya')

#set operations
set1={1,2,3,4}
set2={3,4,5,6}

print(set1.union(set2))          # combines with no duplicates

print(set1.intersection(set2))   # common elements (returns duplicates)

print(set1.difference(set2))     # non duplicates in set1

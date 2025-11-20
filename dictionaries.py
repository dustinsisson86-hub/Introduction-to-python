#dictionaries store data in key value pairs {}

students = {
    'name':'dustin',
    'age' : 39,
    'major':'coding'

}
print(students)

#accessing items
print(students['name'])


#add new item
students['graduation_year'] =2025
print(students)

#changing values
students['age']= 25
print(students)

# remove items
students.pop('major')
print(students)

#check if key exists
if 'name' in students:
    print('yes it is')

# nested dictionarie
students = { 
    'student1': {'name':'dustin', 'age': 30},
    'student2': {'name':'alan','age': 50}
}
print(students['student1']['name'])# access to nested value


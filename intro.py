print("hello world from python")





#create a variable
name = "Dustin "
age = 39
print(name)
middle_name = "Alan"
last_name = "Sisson"
#concatination
print("My name is:" + name + ", and i am  " + str(age) + "years old")


# f  format =  f""" or f""

print(f"M name is: {name}, and i am {age} years old")
print(f"""
      dustin
      sisson
      printing

""")

#type() function helps us kno data type of variable
print(type(name))
print(type(age))


#casting
# helps convert diff data types
print(20+int("20"))
print(20+age)

#input method
# is going to allow us to interact with the terminal and pass variables
#print(input("enter your name here"))
#print(type(input("enter your name here")))

#new_age = input("enter your age here:")
#print(new_age + age)
#print(str(age) + new_age)


x = int(input(""))

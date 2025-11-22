# Set the correct password
correct_password = "secret123"

# Keep asking until the correct password is entered
while True:
    # Ask the user to enter a password
    password = input("Enter the password: ")
    
    # Check if it's correct
    if password == correct_password:
        print("Access Granted!")
        break
    else:
        print("WRONG! Try Again!")
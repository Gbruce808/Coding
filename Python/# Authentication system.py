# Authentication system
# Predefined Username and Password, stored as strings
Username = "Godfrey"
current_password = "Bruce$900820"
# Prompting the user for their username
input_username = str(input("Please enter your username: "))
# Evaluation of the string entered by the user when prompted for their username. 
if input_username == Username:
    # Prompting the user for their password 
    input_password = str(input("Please enter your password: "))
    # Evaluation of the string entered by the user when prompted for their password.    
    if input_password == current_password:
        # Operation to follow if password is correct. 
        print("Login successful.")
    # Condition to follow if evaluation is unsuccessful.
    else:
        # Operation to follow if password in incorrect.
        print("You have entered the incorrect password. Closing application.")
# Condition to follow if evaluation is unsuccessful.
else:
    # Operation to follow if username in incorrect.
    print("Username not recognized. Closing application.")

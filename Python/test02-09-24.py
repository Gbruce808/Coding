# Creating a while loop to start of the program
while True:
    try:
        # Prompting user to enter an integer
        input_number = int(input("Enter a positive integer: "))
        # Storing the value received by user into a new variable.
        num = input_number
        # Evaluation of num to ensure it's not zero or any integer below it, as this is for factorials
        if num < 0:
            # Error handling an incorrect input for entered numbers below zero
            print("The number must be a positive integer greater than 0.")
        # Conditional for value if larger than zero
        elif num > 0:
            # creating variable for factorial and assign the value 1
            factorial = 1
            # creating new variable to prevent confusion in the following step
            number = num   
            # setting while loop for arithmetic operations for the value of entered number's factorial 
            while number > 0:
                factorial *= number
                number -= 1
            # structured f string to organize how the information is read.
            print(f"Factorial for {num} is {factorial}.")
            break
    # Error handling        
    except ValueError:
        print("Please enter a positive integer.")

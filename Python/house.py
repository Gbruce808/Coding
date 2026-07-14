def print_pyramid():
    # Number of rows
    rows = 5

    # Loop through each row
    for i in range(rows):
        # Calculate the number of spaces before the first asterisk in the current row
        spaces = ' ' * (8 - 2 * i)

        # Create the row's asterisks, with 2*i + 1 asterisks (odd numbers)
        asterisks = ' '.join('*' * (2 * i + 1))

        # Print the row with spaces before it
        print(spaces + asterisks)

# Call the function to print the pyramid
print_pyramid()

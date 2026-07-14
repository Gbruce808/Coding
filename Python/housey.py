def print_pyramid_with_walls():
    # Number of rows
    rows = 5

    # Loop through each row to print the pyramid
    for i in range(rows):
        # Calculate the number of spaces before the first asterisk in the current row
        spaces = ' ' * (8 - 2 * i)

        # Create the row's asterisks, with 2*i + 1 asterisks (odd numbers)
        asterisks = ' '.join('*' * (2 * i + 1))

        # Print the row with spaces before it
        print(spaces + asterisks)
    
    # Print the walls starting from the second asterisk on line 5
    wall_spaces = ' ' * 2  # First wall starts 2 spaces from the start of the line
    # Adding 11 spaces after the first wall, then placing another asterisk
    wall = wall_spaces + '*' + ' ' * 11 + '*'
    print(wall)

# Call the function to print the pyramid with walls
print_pyramid_with_walls()

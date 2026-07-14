# Getting the user input for the height of the pyramid
p_height = int(input("Please enter the height of the pyramid: "))
# Setting a FOR loop to generate the pyramid
for num in range(1, p_height + 1):
# Write spaces
    spaces = (" " * (p_height - num))
# Write Asterisks
    asterix = ("*" * (2 * num -1))
# Print Pyramid
    print(spaces + asterix)
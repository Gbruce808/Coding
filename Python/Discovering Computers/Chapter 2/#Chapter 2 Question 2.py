#Chapter 2 question 2

# 2. Sales Prediction A company has determined that its annual profit is typically 23 percent of total sales. 
# Write a program that asks the user to enter the projected amount of total sales, then displays the profit that will be made from that amount.
# Hint: Use the value 0.23 to represent 23 percent.

# This is an input variable to get the projected total sales for the year and accept it as float data type
get_total_sales = float(input('Please enter projected total sales this year... '))

# Assigning a new variable to handle the figure we get from the input variable
total_sales = get_total_sales

# Assigning the profit percentage to a variable, it is described in float notation
annual_profit_percentage = float(0.23)


# The calculation to find the annual profit value
annual_profit = total_sales * annual_profit_percentage

# Displaying results in an F string along with a message.
print(f'The projected annual profit for 2024 is, R {annual_profit}')
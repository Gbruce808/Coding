#Chapter2 Question 8

# Tip, Tax, and Total
# Write a program that calculates the total amount of a meal purchased at a restaurant. 
# The program should ask the user to enter the charge for the food, then calculate the amounts of a 18 percent tip and 7 percent sales tax. 
# Display each of these amounts and the total.

init_meal_price = float(input("please enter the price of the meal as seen on the menu... "))
tip_cost = init_meal_price * 0.18
sales_tax = init_meal_price * 0.07
total_incl_VATandTIP = init_meal_price + sales_tax + tip_cost

print(f"Cost of meal         R {init_meal_price} ")
print(f"Tip (18%)            R {tip_cost})")
print(f"Sales tax            R {sales_tax}")
print(f"Total Cost           R {total_incl_VATandTIP}")





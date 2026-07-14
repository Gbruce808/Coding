# Chapter 2 Question 4

#4. Total Purchase 
# A customer in a store is purchasing five items. 
# Write a program that asks for the price of each item, then displays the subtotal of the sale, the amount of sales tax, and the total. 
# Assume the sales tax is 7 percent.

# This is a fixed value for sales tax, so i decided to keep it on top
sales_tax = 0.07


#These 5 strings are to obtain the prices of the 5 items being purchased. (while or for loop would work better)
item1 = float(input("Enter the price of item... "))
item2 = float(input("Enter the price of item... "))
item3 = float(input("Enter the price of item... "))
item4 = float(input("Enter the price of item... "))
item5 = float(input("Enter the price of item... "))


# Calculation of total costs before tax 
total_items_cost = item1 + item2 + item3 + item4 + item5

#Calculation of total costs after tax
after_tax_total = (total_items_cost + (sales_tax * total_items_cost))

#Displaying results using an F string
print(f"The subtotal of sale is: R {total_items_cost}, the cost of sales tax is 7%: R {total_items_cost * sales_tax}, bringing the Total to: R {after_tax_total}")
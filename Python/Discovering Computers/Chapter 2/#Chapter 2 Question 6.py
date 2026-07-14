# Chapter 2 Question 6
# Payment instalments 
# Write a program that asks the user to enter the amount of a purchase and the desired number of payment instalments. 
# The program should add 5 percent to the amount to get the total purchase amount, and then divide it by the desired number of instalments, 
# then display messages telling the user the total amount of the purchase and how much each instalment will cost.

price_of_purchase = float(input("Please enter the price Item... "))
number_of_instalments = float(input("Please specify the number of instalments... "))
total_purchase_amount = price_of_purchase * 1.05
cost_per_instalment = total_purchase_amount / number_of_instalments

print(f"The total amount for the purchase is : R {total_purchase_amount}, which will be paid over: {number_of_instalments} instalments, each instalment will cost : R {cost_per_instalment} ")
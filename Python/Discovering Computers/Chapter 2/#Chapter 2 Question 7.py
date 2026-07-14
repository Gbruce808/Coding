#Chapter2 Question 7

# Miles-per-Gallon A car’s miles-per-gallon (MPG) can be calculated with the following formula:
# MPG = Miles driven / Gallons of gas used 
# Write a program that asks the user for the number of miles driven and the gallons of gas used. 
# It should calculate the car's MPG and display the result.

miles_driven = float(input("Please enter the distance you've covered so far: "))
gas_used = float(input("Please enter the amount of fuel used so far: "))

mpg = miles_driven / gas_used

print(f"You have covered {miles_driven} miles, using {gas_used} gallons of fuel, Your MPG reading currently is : {mpg}")
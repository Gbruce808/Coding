#Chapter 2 Question 3

# Pounds to Kilograms One pound is equivalent to 0.454 kilograms. 
# Write a program that asks the user to enter the mass of an object in pounds and then calculates and displays the mass of the object in kilograms

# This input variable will get the weight of the user in pounds
input_mass_lbs = float(input("Please enter your current weight in pounds(lbs)... "))

# Assigning inputted value to new variable
mass_lbs = input_mass_lbs

# Conversion ratio
lbs_to_kg_ratio = float(0.454)

# This is the calcualation to get the weight in KGs
mass_kgs = mass_lbs * lbs_to_kg_ratio

# Displaying result using an F string and the value of mass in KGs
print(f"Your mass in Kilograms is, {mass_kgs} KG")


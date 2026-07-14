#Chapter3 Question 5.py

# Mass and Weight

# Scientists measure an object’s mass in kilograms and its weight in newtons. 
# If you know the amount of mass of an object in kilograms, you can calculate its weight in newtons with the following formula:

#       weight = mass * 9.8

# Write a program that asks the user to enter an object’s mass, then calculates its weight. 
# If the object weighs more than 500 newtons, display a message indicating that it is too heavy. 
# If the object weighs less than 100 newtons, display a message indicating that it is too light.

get_mass = float(input("Enter mass: "))
 
mass = get_mass

weight = mass * 9.8

if weight > 500:
    print(f"Too heavy:{weight}")
elif weight < 100:
    print(f"Too light: {weight}")
else:
    print(f"Total weight: {weight}")    
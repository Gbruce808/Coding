#Chapter 2 Question 9

# Circle Measurements
# Write a program that asks the user to enter the radius of a circle. 
# The program should calculate and display the area and circumference of the circle 
# using πr^2  for the area 
# and 
# 2πr for the circumference.

get_radius = float(input("Please enter the radius of circle : "))
pi = 3.14159
circle_radius = get_radius
circle_area = (pi * (circle_radius ** 2))
circle_circumference = (2 * pi * circle_radius)

print(f"The circle's area is : {circle_area}, and the circumference : {circle_circumference}")

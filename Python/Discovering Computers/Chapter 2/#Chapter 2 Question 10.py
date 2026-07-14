#Chapter 2 Question 10

#A cookie recipe calls for the following ingredients:
# •  1.5 cups of sugar
# •  1 cup of butter
# •  2.75 cups of flour
# The recipe produces 48 cookies with this amount of the ingredients. 
# Write a program that asks the user how many cookies he or she wants to make, then displays the number of cups of each ingredient needed for the specified number of cookies.

cups_of_sugar_for_one = 1.5 / 48
cups_of_butter_for_one = 1 / 48
cups_of_flour_for_one = 2.75 / 48

get_num_cookies_to_make = int(input("Please enter the amount of cookies you'd like to make : "))

num_cookies_to_make = get_num_cookies_to_make


sugar_needed = cups_of_sugar_for_one * num_cookies_to_make
butter_needed = cups_of_butter_for_one * num_cookies_to_make
flour_needed = cups_of_flour_for_one * num_cookies_to_make

print(f"""
You will need 
{sugar_needed} cups of sugar,
{butter_needed} cups of butter and
{flour_needed} cups of flour
to make {int(num_cookies_to_make)} cookies.
""")

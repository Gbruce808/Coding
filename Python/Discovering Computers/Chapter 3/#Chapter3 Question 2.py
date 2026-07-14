#Chapter3 Question 2

# Areas of Rectangles 
# The area of a rectangle is the rectangle’s length times its width. 

# Write a program that asks for the length and width of two rectangles. 
# The program should tell the user which rectangle has the greater area, or if the areas are the same.

rec_a_len = float(input("Please specify length of rectangle A: "))
rec_a_wid = float(input("Please psecify width of rectangle A: "))
rec_a_area = rec_a_len * rec_a_wid

rec_b_len = float(input("Please specify length of rectangle B: "))
rec_b_wid = float(input("Please psecify width of rectangle B: "))
rec_b_area = (rec_b_len * rec_b_wid)

if rec_a_area > rec_b_area:
    print("Rectangle A has a larger area")

elif rec_b_area > rec_a_area:
    print("Rectangle B has a larger area")

else:
    print("Rectangle A and rectangle B have the same area")

    


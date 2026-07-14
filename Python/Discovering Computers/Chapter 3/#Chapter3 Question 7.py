#Chapter3 Question 7

# Grade Calculator
# A class has two tests worth 25 points each along with a main exam worth 50 points. 

# For a student to pass the class, they must obtain at least 25 points in the main exam and an overall score of at least 50 points. 

# If a student’s total score is less than 50 or they obtain less than 25 points in the main exam, they receive a grade of “Fail”.  

# Otherwise, their grade is as follows:
# •  If they get more than 80, they get a “Distinction” grade.
# •  If they get less than 80 but more than 60, they get a “Credit” grade.
# •  If they get less than 60, they get a “Pass” grade.

# Write a program that prompts the user to enter their points for both tests and the main exam and converts the values to integers. 

# The program should first check if the points entered for the tests and main exam are valid. 
# If any of the test scores are not between 0 and 25 or the main exam score is not between 0 and 50, the program should display an error message.  
# Otherwise, the program should display the total points and the grade.
exam_pass = False

get_ct_1 = int(input("Please enter your mark for class test 1, 0 - 25: "))
if get_ct_1 >= 26:
    print("Invalid entry")
elif get_ct_1 <= -1:
    print("Invalid entry")
else:
    print("Thanks")   

get_ct_2 = int(input("Please enter your mark for class test 2, 0 - 25: "))
if get_ct_2 >= 26:
    print("Invalid entry")
elif get_ct_2 <= -1:
    print("Invalid entry")

get_exam_mark = int(input("Enter your exam mark, 0 - 50: "))
if get_exam_mark >= 51:
    print("Invalid entry")
elif get_exam_mark <= -1:
    print("Invalid entry")
elif get_exam_mark <= 24:
    print("You have failed the exam and therefore have failed the grade.")
else:
    exam_pass = True

ct1_mark = get_ct_1
ct2_mark = get_ct_2
exam_mark = get_exam_mark

grade = ct1_mark + ct2_mark + exam_mark

if grade >= 101:
    print("INVALID GRADE, please see Instructor")  
elif grade >= 80:
    print(f"Distiction {grade}")    
elif grade >= 60 and exam_pass == True:
    print(f"Credit {grade}")
elif grade >= 50 and exam_pass == True:
    print(f"Pass {grade}")  
else:
    print(f"Fail")




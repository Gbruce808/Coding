#Chapter2 Question 11

# Male and Female Percentages
# Write a program that asks the user for the number of males and the number of females registered in a class. 
# The program should display the percentage of males and females in the class. Hint: Suppose there are 8 males and 12 females in a class. 
# There are 20 students in the class. 
# The percentage of males can be calculated as 8 ÷ 20 = 0.4, or 40%. 
# The percentage of females can be calculated as 12 ÷ 20 = 0.6, or 60%.

male_count = int(input("Please specify the amount of males in the class : "))
female_count = int(input('Please specify the amount of females in the class : '))

class_total = male_count + female_count

male_percentile = ((male_count / class_total) * 100 )
female_percentile = ((female_count / class_total) * 100)

print(f"The class consists of {male_percentile:.2f} % male students ({male_count}) and {female_percentile:.2f} % female students ({female_count}), the total amount of students are {class_total} students")
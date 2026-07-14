##################################################
# Beginner level 1
# Print numbers 1 to 10 

# for number in range(1,11):
#     print(number)

##################################################
# Beginner Level 2
# Sum of first N numbers

# n = int(input('Enter an integer: '))
# total = 0
# for num in range(1, n+1):
#     total += num
# print(total)

##################################################
# Beginner Level 3
# Print Even Numbers Between 1 and 50 use a for loop to print all even numbers in this range.

# for num in range(1,51):
#     if num % 2 == 0:
#         print(num)

##################################################
# Beginner Level 4
# Print Each Character in a String. Given a string, print each character on a new line

# usr_in = str(input('Enter a word: '))
# for letter in usr_in:
#     print(letter)

##################################################
# Beginner Level 5
# Print Multiplication Table of a Number. Ask the user for a number and print its multiplication table up to 10.

# usr_in = int(input('Choose an integer: '))
# for num in range(1,11):
#     result = usr_in * num
#     print(f'{num} : {result}')

##################################################
# Beginner Level 6
# Print All Elements in a List. Goal: Use a loop to print each item in the list.

# fruits = ["apple", "banana", "cherry", "date"]
# for fruit in fruits:
#     print(fruit)

##################################################
# Beginner Level 7
# Count Down from 10 to 1. Goal: Print numbers from 10 down to 1 using a for loop.

# for num in range (10,0, -1):
#     print(num)
    
##################################################
# Beginner Level 8
# Find the Largest Number in a List. Goal: Loop through a list and find the largest number.

# numbers = [4, 7, 1, 9, 12, 3]
# print(max(numbers))

##################################################
# Beginner Level 9
# Count How Many Times a Character Appears in a String. Goal: Count how many times the letter 'a' appears in a given string.

# counter = 0
# text = "banana"
# for l in text:
#     if l == 'a':
#         counter += 1
# print(counter)
        
##################################################
# Beginner Level 10
# Add Up All Even Numbers in a List. Goal: Only add numbers that are even.
        
# nums = [1, 4, 5, 6, 9, 10, 14]
# even_num_sum = 0
# for n in nums:    
#     if n % 2 == 0:
#         even_num_sum += n
# print(even_num_sum)

##################################################
# Beginner Level 11
# Replace All Zeros with "zero". Goal: Loop through a list and replace every 0 with the word "zero".

# data = [1, 0, 5, 0, 3]

# for num in range(len(data)):        # len(data) = 5, but we use len(data) because the length is subject to change
#     if data[num] == 0:              # if... data[index] is equal to 0
#         data[num] = 'zero'          # then data[index (which is equal to 0)] = 'zero'
# print(data)

##################################################
# Beginner Level 12
# Print Each Word from a Sentence. Goal: Use a loop to print each word from a sentence.

# sentence = "I am learning Python"
# words = sentence.split()
# for word in words:
#     print(word)
    
##################################################
# Beginner Level 13
# Find All Odd Numbers from 1 to 20. Goal: Print all odd numbers from 1 to 20.

# for num in range(0, 21):
#     if num % 2 != 0:
#         print(num)

##################################################
# Beginner Level 14
# Print the Index of Each Item in a List. Goal: Use a loop to print the index and the value.

# colors = ["red", "blue", "green"]
# for item in range(len(colors)):
#     print(f'Index {item}: {colors[item]}')

##################################################
# Beginner Level 15
#  Create a New List with Doubled Values. Goal: Create a new list where each value is twice the original.

original = [2, 5, 8]
doubled = []

for num in original:
    dbl = num * 2
    doubled.append(dbl)




print(doubled)
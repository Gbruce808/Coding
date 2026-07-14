#This is a simple budgeting tool to determine if an item is affordable after salary deduction and monthly expenses.

name = (input('What is your name?')) + str(',')
salary = float(input('What is your salary after deductions?     '))
exp1 = float(input("Total monthly expenses?     "))
exp2 = float(input("Total for unexpected expenses?     "))
balancenotify = str("this is your remaining balance, R")
pocket = salary - (exp1 + exp2)

print(name, balancenotify, pocket)

pur1 = float(input("Item cost:  "))

if pur1 > pocket:
    print("You dont have the money to purchase this item")
elif pur1 <= pocket:
    print("You can afford this Item")
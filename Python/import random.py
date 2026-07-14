#Create func that handles the total of two functions that gets info from user
def calc():
    print (get_num1 + get_num2)

def get_num1(num1):
    num1 = print(input("enter digit... "))
    return num1

def get_num2(num2):
    num2 = print(input("enter another digit... "))
    return num2

calc()
# Function control 
def func1():
    print('This is func 1')
def func2():
    print('This is func 2')
def func3():
    print('This is func 3') 
def func4():
    print('This is func 4')
def func5():
    print('This is func 5')
def func6():
    print('This is func 6')

# List control 
list_of_func = [func1,func2,func3]   
list_of_func.append(func4)
list_of_func.append(func5)
list_of_func.append(func6)

list_size = len(list_of_func)

# Loop control 
state = True
def loop(state, list_of_func, list_size):
    while state == True:
        try:
            usr_input = int(input('Choose a function id 1-6: '))
            if usr_input <= list_size and usr_input != 0:
                list_of_func[usr_input - 1]()
            else:
                print('invalid input')
                state = False
        except ValueError:
            print('Enter valid integer 1-5: ')
            state = True

# Call loop 
loop(state, list_of_func, list_size)



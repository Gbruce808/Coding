# Task list to store tasks
task_list = []

# On/Off switch - while run_8 =1 the program runs
run_8 = 1

def main_menu():
    print("1: Create a new task\n2: Delete an existing task\n3: View Tasks\n0: Exit\n")
    
# Create a task and add it to the task_list return the task name
def create_task():
    task_name = str(input("\nEnter task name: \n"))
    
    if task_name in task_list:
        print(f"\nThere are currently: {len(task_list)} task/s active\n")
        print("Task already exists\n")
    else:    
        task_list.append(task_name)
    
    return task_name

def dlt_task():
    # Display tasks in task_list
    for index, task in enumerate(task_list, start = 1):
        print("\n", index, "-", task)
    if len(task_list) == 0:
        print("\nNo current tasks active.\n")
        return
    else:
        dlt_task_name = int(input("\nWhich task would you like to delete?: \n"))
    
    if dlt_task_name < 1:
        print("Invalid index")
    elif dlt_task_name > len(task_list):
        print("Invalid Index")
    else: 
        index = dlt_task_name
        task_list.pop(dlt_task_name -1)

def view_tasks():
    print("\nCurrent Tasks: \n")
    for index, task in enumerate(task_list, start = 1):
        print(index,"-", task)
    
    print(f"\nThere are currently: {len(task_list)} task/s active\n")
    


while run_8 == 1:
    print("\nToDoodle\n")
    
    main_menu()
    usr_choice = int(input("Please select an option:"))

    if usr_choice == 1:
        create_task()
    elif usr_choice == 2:
        dlt_task()
    elif usr_choice == 3:
        view_tasks()
    elif usr_choice == 0:
        run_8 = 0

    else:
        print("\nInvalid option selected\n")
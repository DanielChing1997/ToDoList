ToDo = {}

def display_menu():
    return input('''Please make a choice
                   Press 1 to add a task to the list
                   Press 2 to delete a task from the list
                   Press 3 to quit
                   Make your choice: ''')
    
def main():
    while True:
        choice = display_menu()
        if choice == "1":
            addtask()
        elif choice == "2":
            deltask()
        elif choice == "3":
            print("Thank you for using ToDoList")
            break
        else:
            print("Please enter a valid choice")
            


def addtask():
    task = input("Please enter your task: ")
    priority = input("Please enter the priority of this task: ")
    ToDo[task] = priority
    print(ToDo)

def deltask():
    delete = input("Please enter the task you'd like to delete: ")
    del ToDo[delete]
    print(f'Your new list is {ToDo}')
    

main()
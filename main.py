todo_list = []
#defining Add function
def add_task():
    task = input("Enter your task :")
    todo_list.append({"task" :task , "status ": "pending!"})
    print("New task Added successfully !!\n")
# defining View function     
def view_task():
    print("your to do list :")    
    if len(todo_list) == 0:
        print("you don't have any pending task ")
    else :    
        for index, task in enumerate(todo_list , 1):
            print(f"{index}:{task}")
# defining Remove function            
def remove_task():
    if len(todo_list) == 0:
        print("List is Empty")
    else:
        search_index = int(input("Enter the task you want to remove :")) -1
        if 0 <= search_index < len(todo_list) :
            removed_task = todo_list.pop(search_index)
            print(f"removed task : {removed_task}\n")
        else :
            print("Invalid task number !!\n")
#defining marked function            
def mark_done():
     
     if len(todo_list) == 0:
        print("List is Empty")
     else:

        search_index = int(input("Enter the task you want to mark as done :")) -1
        if 0 <= search_index < len(todo_list) :
            todo_list[search_index]['status'] = 'done'
            print(f" task {todo_list [search_index] ['task']} been mark as complete\n")
        else :
            print("Invalid task number !!\n")





    

#main menu function 
def menu():
    while(True):  
        try:
            print("MAIN MENU")
            print("1 : Add a task ")
            print ("2: View all tasks")
            print("3: Remove a task")
            print("4 : Mark a task as completed ")
            print("5 : exit")
    
            choice = int(input("Enter your choice:"))
            if choice == 1:
                add_task()
            elif choice == 2:
                view_task()
            elif choice == 3:
                remove_task()
            elif choice == 4:
                mark_done()
            elif choice == 5:
                print("task existing !!")
                exit()
            else:
                print("invalid choice !! Try again !!")
        except ValueError:
            print("invalid choise")

menu()
def task():
    task = []#empty list
    # Greet
    print("!!!Welcome to Task Manager!!!")

    total_task = int(input("Enter the task number:"))
    
    for i in range(1,total_task+1):
        task_name = input(f"Enter the task{i}:")
        task.append(task_name)

    print(f"Today's task are \n{task}:")

    while True:
        operations = int(input("Select the options 1-Add\n 2-Update\n 3-Delete\n 4-View\n 5-Exit"))
        if operations == 1:
            add = input("Enter the task you want to add:")
            task.append(add)
            print(f"The task {task} has been added.")

        elif operations == 2:
            updated_task = input("Enter the task you want to update:")
            if updated_task in task:
                upd = input("Enter the new task name:")
                ind = task.index(updated_task)
                task[ind] = upd
                print(f"The updated task is: {upd}")
            else:
                print("Sorry this task is not existed in list.")

        elif operations == 3:
            deleted_task = input("Enter the task name you want to delete:")
            if deleted_task in task:
                ind = task.index(deleted_task)
                del task[ind]
                print(f"The task {deleted_task} has been deleted...")

        elif operations == 4:
            print(f"Total tasks {task} are:")

        elif operations == 5:
            print(f"Program is closing....")

task()




     
  

 

    
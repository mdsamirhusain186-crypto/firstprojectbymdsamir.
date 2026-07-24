def task():
    tasks = []
    print("---welcome to the task management app---")

    total_task = int(input("Enter how many you want to do = "))
    for i in range(1, total_task + 1):
        task_name = input(f"enter task {i} = ")
        tasks.append(task_name)

    print(f"Today's tasks are\n{tasks}")

    while True:
        try:
            operation = int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop/"))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if operation == 1:
            add = input("enter task you want to add = ")
            tasks.append(add)
        elif operation == 2:
            updated_val = input("enter your task you want to update = ")
            if updated_val in tasks:
                up = input("enter your new task = ")
                ind = tasks.index(updated_val)
                tasks[ind] = up
                print(f"update task {up}")
        elif operation == 3:
            del_val = input("which task you want to delete =")
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been deleted")
        elif operation == 4:
            print(f"Total tasks = {tasks}")
        elif operation == 5:
            print("closing the program")
            break
        else:
            print("Invalid input")


task()
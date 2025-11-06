#  **To-Do List App (Console Version)**

# User can:

# * Add a task
# * View tasks
# * Delete a task
# * Mark task as complete

# *(Concepts: Lists, Loops, Functions, File I/O)*

class to_do_list:
    tasks = []

    while True:
        print("1. Add task")
        print("2. remvoe task")
        print("3. show task")
        print("4. quit")
        choice = input("Enter your choice")

        if choice == "1":
            tast = input("Enter your task:")
            tasks.append(tast)
        elif choice == "2":
            task = input("Enter your task:")
            if task in tasks:
                tasks.remove(task)
            else:
                print("task not found")
        elif choice == "3":
            print("tasks:")
            for task in tasks:
                print("_" + task)
        elif choice == "4":
            break
        else:
            print("invalid choise")

to_do_list()



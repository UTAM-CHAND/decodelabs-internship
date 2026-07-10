tasks = []
task_id = 1

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter task title: ")

        task = {
            "id": task_id,
            "title": title
        }

        tasks.append(task)
        task_id += 1

        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks found.")
        else:
            print("\nTask List:")
            for task in tasks:
                print(f"ID: {task['id']} | Task: {task['title']}")

    elif choice == "3":
        print("Exiting Program...")
        break

    else:
        print("Invalid choice!")
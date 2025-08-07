tasks = []

def show_menu():
    print("\n===== TO-DO LIST =====")
    print("1. Add Tasks")
    print("2. View All Tasks")
    print("3. Mark Task as Done")
    print("4. Remove Tasks")
    print("5. Exit")


def add_task():
    task_input = input("Enter your tasks (separate with commas): ")
    task_list = [t.strip() for t in task_input.split(",")]
    for task in task_list:
        tasks.append({"task": task, "done": False})
    print(f"Added {len(task_list)} tasks successfully!")


def view_tasks():
    if not tasks:
        print("No tasks yet. Add tasks first.")
    else:
        print("\nYour tasks:")
        for i, t in enumerate(tasks, 1):
            status = "Done" if t["done"] else "Not Done"
            print(f"{i}. {t['task']} [{status}]")


def mark_done():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to mark as done: "))
            if 1 <= num <= len(tasks):
                tasks[num-1]["done"] = True
                print(f"Task '{tasks[num-1]['task']}' marked as done")
            else:
                print("Invalid task number")
        except ValueError:
            print("Please enter a valid number.")


def remove_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num-1)
                print(f"Task '{removed['task']}' removed")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")


# Main loop
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        print("Thanks for using the To-Do List App. Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")

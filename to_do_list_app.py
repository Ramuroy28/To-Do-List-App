tasks = []  
def show_menu():
    print("\n=====  TO-DO LIST APP =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Mark Task as Done")
    print("5. Exit")


def view_tasks():
    if not tasks:
        print("No tasks added yet.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = " Done" if task['done'] else "Not Done"
            print(f"{i}. {task['title']}  -->  {status}")


def add_task():
    title = input("Enter new task: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print(f" Task '{title}' added successfully!")
    else:
        print(" Task name cannot be empty.")


def remove_task():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to remove: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f" Task '{removed['title']}' removed successfully.")
            else:
                print(" Invalid task number.")
        except ValueError:
            print(" Please enter a valid number.")


def mark_done():
    view_tasks()
    if tasks:
        try:
            num = int(input("Enter task number to mark as done: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]['done'] = True
                print(f" Task '{tasks[num - 1]['title']}' marked as done.")
            else:
                print(" Invalid task number.")
        except ValueError:
            print(" Please enter a valid number.")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            remove_task()
        elif choice == '4':
            mark_done()
        elif choice == '5':
            print("Exiting To-Do List App. Have a great day!")
            break
        else:
            print(" Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

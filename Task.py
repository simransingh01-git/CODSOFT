
# TASK-1:-
# TO DO LIST:-
tasks = []
def show_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        print()

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added!")

def update_task():
    show_tasks()
    try:
        num = int(input("Enter task number to update: "))
        new_task = input("Enter new task: ")
        tasks[num-1] = new_task
        print("Task updated!")
    except:
        print("Invalid choice.")

def delete_task():
    show_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks.pop(num-1)
        print(f"Task '{removed}' deleted!")
    except:
        print("Invalid choice.")

def main():
    while True:
        print("\n--- MENU ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Update task")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()

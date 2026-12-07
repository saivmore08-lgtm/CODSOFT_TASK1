from datetime import datetime
import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

def add_task():
    task = input("Enter your new task: ")

    if not task.strip():
        print("Task cannot be empty!")
        return

    tasks.append({
    "name": task,
    "status": "Pending",
    "created_at": datetime.now().strftime("%d-%m-%Y %I:%M %p")
})
    save_tasks()
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\n===== YOUR TO-DO LIST =====")

        for i, task in enumerate(tasks, start=1):
         print(f"{i}. {task['name']} - {task['status']} - Created: {task.get('created_at', 'Not available')}")
         
def update_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number to update: "))

            if 1 <= number <= len(tasks):
                new_name = input("Enter updated task: ")

                if not new_name.strip():
                    print("Task cannot be empty!")
                    return

                tasks[number - 1]["name"] = new_name
                save_tasks()
                print("Task updated successfully!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

def complete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number to complete: "))

            if 1 <= number <= len(tasks):
                tasks[number - 1]["status"] = "Completed"
                save_tasks()
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

def delete_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number to delete: "))

            if 1 <= number <= len(tasks):
                confirm = input("Are you sure you want to delete this task? (yes/no): ")

                if confirm.lower() == "yes":
                    tasks.pop(number - 1)
                    save_tasks()
                    print("Task deleted successfully!")
                else:
                    print("Task deletion cancelled.")

            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print("Thank you for using To-Do List Application!")
        break
    else:
        print("Invalid choice! Please try again.")

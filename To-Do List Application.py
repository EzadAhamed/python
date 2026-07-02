class Task:
    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_completed(self):
        self.completed = True


tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available.")
    for i, task in enumerate(tasks):
        status = "✔" if task.completed else "✘"
        print(f"{i+1}. {task.description} [{status}]")


while True:
    print("\n1. Add Task\n2. View Tasks\n3. Mark Completed\n4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        desc = input("Enter task: ")
        tasks.append(Task(desc))

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        num = int(input("Enter task number: ")) - 1
        if 0 <= num < len(tasks):
            tasks[num].mark_completed()
        else:
            print("Invalid task number!")

    elif choice == "4":
        break

    else:
        print("Invalid choice!")
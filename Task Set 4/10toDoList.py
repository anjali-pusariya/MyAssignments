class Task:
     # Initialize task name, description, and completion status
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.completed = False

    def mark_complete(self):
        self.completed = True

# Return a string representation of the task
    def __str__(self):
        status = "Done" if self.completed else "Not Done"
        return f"{self.name}: {self.description} [{status}]"
    
# Class to manage a list of tasks
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, description):
        task = Task(name, description)
        self.tasks.append(task)
        print("Task added successfully!")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_complete()
            print("Task marked as complete!")
        else:
            print("Invalid task number!")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return
        for i, task in enumerate(self.tasks):
            print(f"{i}. {task}")

# Main loop
def main():
    manager = TaskManager()

    while True:
        print("\n=== Task Manager ===")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. Show All Tasks")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            name = input("Enter task name: ")
            description = input("Enter task description: ")
            manager.add_task(name, description)

        elif choice == '2':
            manager.show_tasks()
            index = int(input("Enter task number to mark complete: "))
            manager.complete_task(index)

        elif choice == '3':
            manager.show_tasks()

        elif choice == '4':
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")

main()

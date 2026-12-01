"""Task 3: Console task manager with CRUD operations (list storage)."""


class Task:
    def __init__(self, task_id, title, description, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status

    def __str__(self):
        return f"[{self.task_id}] {self.title} | {self.description} | Status: {self.status}"


tasks = []
next_id = 1


def create_task():
    global next_id
    title = input("Title: ").strip()
    if title == "":
        print("Title cannot be empty.")
        return
    description = input("Description: ").strip()
    tasks.append(Task(next_id, title, description))
    print(f"Task {next_id} added.")
    next_id += 1


def read_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
        return
    print("\n--- Your Tasks ---")
    for task in tasks:
        print(task)


def find_task(task_id):
    for task in tasks:
        if task.task_id == task_id:
            return task
    return None


def ask_id(action):
    text = input(f"Enter the ID of the task to {action}: ").strip()
    if not text.isdigit():
        print("Please enter a valid number.")
        return None
    task = find_task(int(text))
    if task is None:
        print("No task with that ID.")
    return task


def update_task():
    task = ask_id("update")
    if task is None:
        return
    print("Leave a field empty to keep the current value.")
    title = input(f"New title ({task.title}): ").strip()
    description = input(f"New description ({task.description}): ").strip()
    status = input("New status (Pending/Done): ").strip().capitalize()
    if title:
        task.title = title
    if description:
        task.description = description
    if status in ("Pending", "Done"):
        task.status = status
    elif status != "":
        print("Status not changed (use Pending or Done).")
    print("Task updated.")


def delete_task():
    task = ask_id("delete")
    if task is None:
        return
    tasks.remove(task)
    print("Task deleted.")


def main():
    print("=== Task Manager ===")
    while True:
        print("\n1. Add task\n2. View tasks\n3. Update task\n4. Delete task\n5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            create_task()
        elif choice == "2":
            read_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()

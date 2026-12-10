# main.py
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks,
)


def main():
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. Track Progress")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")
                add_task(title, description, due_date)

            elif choice == "2":
                if len(tasks) == 0:
                    print("No tasks available.")
                    continue

                for i, task in enumerate(tasks):
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{i + 1}. {task['title']} - {status}")

                number = int(input("Enter task number to mark as complete: "))
                mark_task_as_complete(number - 1)

            elif choice == "3":
                view_pending_tasks()

            elif choice == "4":
                print(f"Task completion progress: {calculate_progress():.2f}%")

            elif choice == "5":
                print("Exiting Task Management System.")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, IndexError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
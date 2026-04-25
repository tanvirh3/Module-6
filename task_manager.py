"""
Md. Tanvir Hassan
"""

import json
import os


class TaskManager:
    def __init__(self):
        self.filename = "tasks.json"
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    self.tasks = json.load(file)
            except json.JSONDecodeError:
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump(self.tasks, file, indent=4)

    def add_task(self):
        title = input("Enter Title: ")
        description = input("Enter Description: ")

        if not title.strip():
            print("Error: Task title cannot be empty. Task not added.")
            return

        task = {
            "title": title,
            "description": description
        }

        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        print("\n===== Task List =====")
        for i, task in enumerate(self.tasks, start=1):
            print(f"{i}. Title: {task['title']}")
            print(f"   Description: {task['description']}")

    def delete_task(self):
        if not self.tasks:
            print("No tasks to delete.")
            return

        self.view_tasks()

        try:
            task_number = int(input("Enter task number to delete: "))
            if 1 <= task_number <= len(self.tasks):
                deleted_task = self.tasks.pop(task_number - 1)
                self.save_tasks()
                print(f"Task '{deleted_task['title']}' deleted successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    def run(self):
        while True:
            print("\n===== Task Tracker =====")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Delete Task")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.delete_task()
            elif choice == "4":
                print("Exiting Task Tracker. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


task_manager = TaskManager()
task_manager.run()
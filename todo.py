import json
import os

class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def mark_done(self):
        self.completed = True

    def to_dict(self):
        return {"title": self.title, "completed": self.completed}


class ToDoList:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def add_task(self, title):
        self.tasks.append(Task(title))
        self.save_tasks()

    def show_tasks(self):
        if not self.tasks:
            print("\nNo tasks yet!\n")
            return
        print("\nYour Tasks:")
        for idx, t in enumerate(self.tasks, 1):
            status = "✔️ Done" if t.completed else "❌ Not Done"
            print(f"{idx}. {t.title} - {status}")
        print()

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_done()
            self.save_tasks()
        else:
            print("Invalid task number.")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save_tasks()
        else:
            print("Invalid task number.")

    def save_tasks(self):
        with open(self.filename, "w") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=4)

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for item in data:
                    self.tasks.append(Task(item["title"], item["completed"]))

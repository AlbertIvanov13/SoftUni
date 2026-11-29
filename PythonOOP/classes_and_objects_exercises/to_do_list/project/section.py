from project.task import Task

class Section:
    def __init__(self, name: str):
        self.name = name
        self.tasks: list[Task] = []

    def add_task(self, new_task: Task) -> str:
        if new_task not in self.tasks:
            self.tasks.append(new_task)
            return f"Task {new_task.details()} is added to the section"
        return f"Task is already in the section {self.name}"

    def complete_task(self, task_name: str) -> str:
        for t in self.tasks:
            if t.name == task_name:
                t.completed = True
                return f"Completed task {task_name}"
        return f"Could not find task with the name {task_name}"

    def clean_section(self) -> str:
        count_of_removed_tasks = 0
        for t in range(len(self.tasks) - 1, -1, -1):
            if self.tasks[t].completed:
                count_of_removed_tasks += 1
                self.tasks.remove(self.tasks[t])
        return f"Cleared {count_of_removed_tasks} tasks."

    def view_section(self) -> str:
        result = ""
        result += f"Section {self.name}:\n"
        for t in self.tasks:
            result += f"{t.details()}\n"
        return result
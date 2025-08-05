import json
import os
from typing import List, Dict, Any

class Task:
    def __init__(self, name: str, description: str, steps: List[str]):
        self.name = name
        self.description = description
        self.steps = steps
        self.completed_steps = 0

    def complete_step(self):
        if self.completed_steps < len(self.steps):
            self.completed_steps += 1

    def is_complete(self) -> bool:
        return self.completed_steps == len(self.steps)

    def progress(self) -> float:
        return self.completed_steps / len(self.steps) if self.steps else 0.0

class TaskPlanner:
    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def get_progress(self) -> Dict[str, float]:
        return {task.name: task.progress() for task in self.tasks}

    def save_tasks(self, filename: str):
        with open(filename, 'w') as f:
            json.dump([task.__dict__ for task in self.tasks], f)

    def load_tasks(self, filename: str):
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                tasks_data = json.load(f)
                self.tasks = [Task(**task) for task in tasks_data]

    def execute_task(self, task_name: str):
        for task in self.tasks:
            if task.name == task_name:
                for step in task.steps:
                    print(f"Executing step: {step}")
                    task.complete_step()
                    print(f"Progress: {task.progress() * 100:.2f}%")
                print(f"Task '{task.name}' completed!")

def main():
    planner = TaskPlanner()
    planner.load_tasks('tasks.json')

    # Example tasks
    task1 = Task("Code Review", "Review the proposed code changes", ["Check code style", "Test functionality", "Approve changes"])
    task2 = Task("Documentation", "Update the project documentation", ["Add new features", "Update examples", "Proofread"])

    planner.add_task(task1)
    planner.add_task(task2)

    planner.execute_task("Code Review")
    planner.save_tasks('tasks.json')

if __name__ == "__main__":
    main()
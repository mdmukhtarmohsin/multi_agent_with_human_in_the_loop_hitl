import os
import json
import difflib
from typing import List, Dict, Any

class ExecutionControl:
    def __init__(self):
        self.tasks = []
        self.checkpoints = []
        self.current_task_index = 0

    def add_task(self, task: str):
        """Add a new task to the execution queue."""
        self.tasks.append(task)

    def execute_tasks(self):
        """Execute tasks in the queue with human approval."""
        for index, task in enumerate(self.tasks):
            print(f"Executing task {index + 1}/{len(self.tasks)}: {task}")
            if not self.request_approval(task):
                print("Task execution aborted by user.")
                break
            self.perform_task(task)
            self.save_checkpoint(index)

    def request_approval(self, task: str) -> bool:
        """Request user approval for a task."""
        approval = input(f"Do you approve the execution of the task: '{task}'? (yes/no): ")
        return approval.lower() == 'yes'

    def perform_task(self, task: str):
        """Perform the actual task execution."""
        print(f"Task '{task}' executed successfully.")

    def save_checkpoint(self, index: int):
        """Save the current state as a checkpoint."""
        self.checkpoints.append({
            'task_index': index,
            'tasks': self.tasks[:],
        })
        print(f"Checkpoint saved at task index {index}.")

    def resume_from_checkpoint(self, index: int):
        """Resume execution from a specific checkpoint."""
        if index < len(self.checkpoints):
            checkpoint = self.checkpoints[index]
            self.tasks = checkpoint['tasks']
            self.current_task_index = checkpoint['task_index']
            print(f"Resuming from checkpoint {index}.")
            self.execute_tasks()
        else:
            print("Invalid checkpoint index.")

    def show_diff(self, original: str, modified: str) -> str:
        """Show the differences between the original and modified text."""
        diff = difflib.unified_diff(
            original.splitlines(keepends=True),
            modified.splitlines(keepends=True),
            fromfile='original',
            tofile='modified',
        )
        return ''.join(diff)

    def save_to_file(self, filename: str):
        """Save the current tasks and checkpoints to a JSON file."""
        data = {
            'tasks': self.tasks,
            'checkpoints': self.checkpoints,
        }
        with open(filename, 'w') as f:
            json.dump(data, f)
        print(f"Data saved to {filename}.")

    def load_from_file(self, filename: str):
        """Load tasks and checkpoints from a JSON file."""
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                data = json.load(f)
                self.tasks = data.get('tasks', [])
                self.checkpoints = data.get('checkpoints', [])
            print(f"Data loaded from {filename}.")
        else:
            print(f"File {filename} does not exist.")

if __name__ == "__main__":
    execution_control = ExecutionControl()
    execution_control.add_task("Task 1: Update configuration file.")
    execution_control.add_task("Task 2: Deploy application.")
    execution_control.execute_tasks()
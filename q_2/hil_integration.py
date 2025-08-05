import os
import difflib
import json
from typing import List, Dict, Any

class ApprovalWorkflow:
    def __init__(self):
        self.approvals = {}

    def request_approval(self, file_path: str, proposed_changes: str) -> bool:
        if file_path not in self.approvals:
            self.approvals[file_path] = []
        approval_request = {
            "proposed_changes": proposed_changes,
            "status": "pending"
        }
        self.approvals[file_path].append(approval_request)
        return True

    def approve_change(self, file_path: str, index: int) -> bool:
        if file_path in self.approvals and 0 <= index < len(self.approvals[file_path]):
            self.approvals[file_path][index]["status"] = "approved"
            return True
        return False

    def reject_change(self, file_path: str, index: int) -> bool:
        if file_path in self.approvals and 0 <= index < len(self.approvals[file_path]):
            self.approvals[file_path][index]["status"] = "rejected"
            return True
        return False

    def get_pending_approvals(self) -> Dict[str, List[Dict[str, Any]]]:
        return {file: changes for file, changes in self.approvals.items() if any(change["status"] == "pending" for change in changes)}

class DiffViewer:
    @staticmethod
    def generate_diff(original: str, modified: str) -> str:
        diff = difflib.unified_diff(original.splitlines(keepends=True), modified.splitlines(keepends=True), lineterm='')
        return ''.join(diff)

class TaskPlanner:
    def __init__(self):
        self.tasks = []

    def add_task(self, task: str) -> None:
        self.tasks.append({"task": task, "completed": False})

    def complete_task(self, index: int) -> bool:
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            return True
        return False

    def get_tasks(self) -> List[Dict[str, Any]]:
        return self.tasks

class HILIntegration:
    def __init__(self):
        self.approval_workflow = ApprovalWorkflow()
        self.diff_viewer = DiffViewer()
        self.task_planner = TaskPlanner()

    def request_file_change_approval(self, file_path: str, original_content: str, modified_content: str) -> None:
        proposed_changes = self.diff_viewer.generate_diff(original_content, modified_content)
        self.approval_workflow.request_approval(file_path, proposed_changes)

    def approve_file_change(self, file_path: str, index: int) -> None:
        self.approval_workflow.approve_change(file_path, index)

    def reject_file_change(self, file_path: str, index: int) -> None:
        self.approval_workflow.reject_change(file_path, index)

    def add_task(self, task: str) -> None:
        self.task_planner.add_task(task)

    def complete_task(self, index: int) -> None:
        self.task_planner.complete_task(index)

    def get_pending_approvals(self) -> Dict[str, List[Dict[str, Any]]]:
        return self.approval_workflow.get_pending_approvals()

    def get_tasks(self) -> List[Dict[str, Any]]:
        return self.task_planner.get_tasks()

if __name__ == "__main__":
    hil = HILIntegration()
    # Example usage
    hil.request_file_change_approval("example.py", "print('Hello World')", "print('Hello, World!')")
    print(hil.get_pending_approvals())
    hil.add_task("Review code changes")
    print(hil.get_tasks())
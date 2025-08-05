import unittest
from unittest.mock import patch, MagicMock
from hil_integration import ApprovalWorkflow, TaskPlanningSystem, ExecutionControl

class TestApprovalWorkflow(unittest.TestCase):

    @patch('hil_integration.ApprovalWorkflow.request_approval')
    def test_request_approval(self, mock_request_approval):
        workflow = ApprovalWorkflow()
        mock_request_approval.return_value = True
        result = workflow.request_approval("Proposed changes to file")
        self.assertTrue(result)
        mock_request_approval.assert_called_once_with("Proposed changes to file")

    def test_visual_diff_display(self):
        workflow = ApprovalWorkflow()
        changes = {"old": "print('Hello')", "new": "print('Hello, World!')"}
        diff = workflow.visual_diff(changes)
        expected_diff = "Old: print('Hello')\nNew: print('Hello, World!')"
        self.assertEqual(diff, expected_diff)

class TestTaskPlanningSystem(unittest.TestCase):

    def test_task_decomposition(self):
        planner = TaskPlanningSystem()
        tasks = planner.decompose_task("Implement feature X")
        expected_tasks = ["Research feature X", "Design feature X", "Implement feature X", "Test feature X"]
        self.assertEqual(tasks, expected_tasks)

    def test_interactive_todo_list(self):
        planner = TaskPlanningSystem()
        planner.add_task("Task 1")
        planner.add_task("Task 2")
        todo_list = planner.get_todo_list()
        self.assertIn("Task 1", todo_list)
        self.assertIn("Task 2", todo_list)

class TestExecutionControl(unittest.TestCase):

    @patch('hil_integration.ExecutionControl.pause_execution')
    def test_pause_execution(self, mock_pause_execution):
        control = ExecutionControl()
        mock_pause_execution.return_value = True
        result = control.pause_execution()
        self.assertTrue(result)
        mock_pause_execution.assert_called_once()

    @patch('hil_integration.ExecutionControl.resume_execution')
    def test_resume_execution(self, mock_resume_execution):
        control = ExecutionControl()
        mock_resume_execution.return_value = True
        result = control.resume_execution()
        self.assertTrue(result)
        mock_resume_execution.assert_called_once()

if __name__ == '__main__':
    unittest.main()
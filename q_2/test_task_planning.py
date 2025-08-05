import unittest
from task_planning import TaskPlanner, ApprovalManager

class TestTaskPlanning(unittest.TestCase):

    def setUp(self):
        self.task_planner = TaskPlanner()
        self.approval_manager = ApprovalManager()

    def test_task_decomposition(self):
        tasks = self.task_planner.decompose_task("Implement approval workflows")
        expected_tasks = [
            "Design interactive approval interfaces",
            "Build human-in-the-loop workflow nodes",
            "Develop intelligent planning capabilities",
            "Implement workflow management features"
        ]
        self.assertEqual(tasks, expected_tasks)

    def test_approval_request(self):
        result = self.approval_manager.request_approval("Proposed changes to file X")
        self.assertTrue(result['approved'], "Approval should be granted for valid requests")

    def test_visual_diff_display(self):
        diff = self.approval_manager.generate_visual_diff("old_code", "new_code")
        self.assertIn("changes", diff, "Visual diff should contain changes information")

    def test_task_execution_control(self):
        self.task_planner.start_task("Implement approval workflows")
        self.task_planner.pause_task()
        self.assertTrue(self.task_planner.is_paused, "Task should be paused")
        self.task_planner.resume_task()
        self.assertFalse(self.task_planner.is_paused, "Task should be resumed")

    def test_error_handling(self):
        with self.assertRaises(Exception):
            self.task_planner.execute_task("Invalid task")

if __name__ == '__main__':
    unittest.main()
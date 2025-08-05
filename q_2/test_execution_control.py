import unittest
from execution_control import ExecutionControl, Task

class TestExecutionControl(unittest.TestCase):

    def setUp(self):
        self.execution_control = ExecutionControl()
        self.task1 = Task("Task 1", "Description of Task 1")
        self.task2 = Task("Task 2", "Description of Task 2")
        self.execution_control.add_task(self.task1)
        self.execution_control.add_task(self.task2)

    def test_add_task(self):
        self.assertEqual(len(self.execution_control.tasks), 2)
        self.execution_control.add_task(Task("Task 3", "Description of Task 3"))
        self.assertEqual(len(self.execution_control.tasks), 3)

    def test_start_task(self):
        self.execution_control.start_task(self.task1)
        self.assertTrue(self.task1.is_running)

    def test_pause_task(self):
        self.execution_control.start_task(self.task1)
        self.execution_control.pause_task(self.task1)
        self.assertFalse(self.task1.is_running)

    def test_resume_task(self):
        self.execution_control.start_task(self.task1)
        self.execution_control.pause_task(self.task1)
        self.execution_control.resume_task(self.task1)
        self.assertTrue(self.task1.is_running)

    def test_complete_task(self):
        self.execution_control.start_task(self.task1)
        self.execution_control.complete_task(self.task1)
        self.assertTrue(self.task1.is_completed)

    def test_interruption_handling(self):
        self.execution_control.start_task(self.task1)
        self.execution_control.interrupt_task(self.task1)
        self.assertFalse(self.task1.is_running)
        self.assertTrue(self.task1.is_interrupted)

    def test_error_handling(self):
        with self.assertRaises(Exception):
            self.execution_control.start_task(None)

    def test_resume_from_checkpoint(self):
        self.execution_control.start_task(self.task1)
        self.execution_control.pause_task(self.task1)
        checkpoint = self.execution_control.create_checkpoint()
        self.execution_control.resume_from_checkpoint(checkpoint)
        self.assertTrue(self.task1.is_running)

if __name__ == '__main__':
    unittest.main()
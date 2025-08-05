import unittest
from approval_ui import ApprovalUI  # Assuming ApprovalUI is the class to be tested

class TestApprovalUI(unittest.TestCase):

    def setUp(self):
        """Set up the ApprovalUI instance for testing."""
        self.approval_ui = ApprovalUI()

    def test_initial_state(self):
        """Test the initial state of the approval UI."""
        self.assertFalse(self.approval_ui.is_approved)
        self.assertFalse(self.approval_ui.is_rejected)
        self.assertEqual(self.approval_ui.current_action, None)

    def test_approve_action(self):
        """Test the approve action."""
        self.approval_ui.approve()
        self.assertTrue(self.approval_ui.is_approved)
        self.assertFalse(self.approval_ui.is_rejected)
        self.assertEqual(self.approval_ui.current_action, 'approved')

    def test_reject_action(self):
        """Test the reject action."""
        self.approval_ui.reject()
        self.assertFalse(self.approval_ui.is_approved)
        self.assertTrue(self.approval_ui.is_rejected)
        self.assertEqual(self.approval_ui.current_action, 'rejected')

    def test_contextual_actions_on_approve(self):
        """Test contextual actions after approval."""
        self.approval_ui.approve()
        actions = self.approval_ui.get_contextual_actions()
        self.assertIn('Proceed with changes', actions)
        self.assertNotIn('Revert changes', actions)

    def test_contextual_actions_on_reject(self):
        """Test contextual actions after rejection."""
        self.approval_ui.reject()
        actions = self.approval_ui.get_contextual_actions()
        self.assertIn('Review changes', actions)
        self.assertNotIn('Proceed with changes', actions)

    def test_visual_diff_viewer(self):
        """Test the visual diff viewer functionality."""
        changes = {'old_code': 'print("Hello World")', 'new_code': 'print("Hello, World!")'}
        diff = self.approval_ui.get_visual_diff(changes)
        self.assertIn('Hello World', diff)
        self.assertIn('Hello, World!', diff)

    def test_side_by_side_comparison(self):
        """Test the side-by-side comparison display."""
        old_code = 'print("Hello World")'
        new_code = 'print("Hello, World!")'
        comparison = self.approval_ui.get_side_by_side_comparison(old_code, new_code)
        self.assertIn(old_code, comparison)
        self.assertIn(new_code, comparison)

if __name__ == '__main__':
    unittest.main()
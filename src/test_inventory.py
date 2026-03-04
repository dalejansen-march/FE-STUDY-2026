import unittest
from src.equipment import Item
from src.manager import InventoryManager

class TestInventoryManager(unittest.TestCase):
    def setUp(self):
        """Set up a fresh manager and item before every test."""
        self.manager = InventoryManager()
        self.camera = Item("C001", "Sony A7III", "Camera")
        self.manager.add_item(self.camera)

    def test_add_and_borrow(self):
        """Test that an item can be borrowed successfully."""
        result = self.manager.borrow_item("C001")
        self.assertTrue(self.camera.is_borrowed)
        self.assertIn("Success", result)

    def test_borrow_already_checked_out(self):
        """Test that you cannot borrow an item twice."""
        self.manager.borrow_item("C001")
        result = self.manager.borrow_item("C001")
        self.assertIn("Error", result)

    def test_return_item(self):
        """Test that returning an item resets its status."""
        self.manager.borrow_item("C001")
        self.manager.return_item("C001")
        self.assertFalse(self.camera.is_borrowed)

if __name__ == "__main__":
    unittest.main()
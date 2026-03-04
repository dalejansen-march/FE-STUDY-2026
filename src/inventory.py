from src.item import Item  # Change this from 'equipment' to 'item'

class InventoryManager:
    def __init__(self):
        self.inventory = {}

    def add_item(self, item):
        self.inventory[item.item_id] = item

    def borrow_item(self, item_id):
        item = self.inventory.get(item_id)
        if not item:
            return "Item not found."
        if item.is_borrowed:
            return f"Error: {item.name} is already borrowed."
        
        item.is_borrowed = True
        return f"Success: {item.name} has been checked out."

    def return_item(self, item_id):
        item = self.inventory.get(item_id)
        if item and item.is_borrowed:
            item.is_borrowed = False
            return f"Success: {item.name} has been returned."
        return "Error: Item was not borrowed or does not exist."

    def list_available(self):
        return [str(item) for item in self.inventory.values() if not item.is_borrowed]
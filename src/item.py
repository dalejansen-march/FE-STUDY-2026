class Item:
    def __init__(self, item_id, name, category):
        self.item_id = item_id
        self.name = name
        self.category = category  # e.g., "Camera" or "Light"
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"[{self.item_id}] {self.name} ({self.category}) - {status}"
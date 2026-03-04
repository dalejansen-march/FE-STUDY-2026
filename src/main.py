from src.equipment import Item
from src.manager import InventoryManager

def main():
    manager = InventoryManager()
    
    # Pre-populating some data for your demonstration
    manager.add_item(Item("C001", "Sony A7III", "Camera"))
    manager.add_item(Item("L001", "Aputure 300D", "Light"))
    manager.add_item(Item("C002", "Canon R6", "Camera"))

    while True:
        print("\n--- Equipment Management System ---")
        print("1. List Available Equipment")
        print("2. Borrow Item")
        print("3. Return Item")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")

        if choice == "1":
            available = manager.list_available()
            if not available:
                print("No items currently available.")
            for item in available:
                print(item)

        elif choice == "2":
            id_to_borrow = input("Enter Item ID to borrow: ")
            print(manager.borrow_item(id_to_borrow))

        elif choice == "3":
            id_to_return = input("Enter Item ID to return: ")
            print(manager.return_item(id_to_return))

        elif choice == "4":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
# Inventory Management System - Rosalada Sari-Sari Store
# Made by: [Justin Troy Rosalada]
#
# This program manages the inventory for "Rosalada Sari-Sari Store".
# You can add items, update quantities, show all items,
# and calculate the total value of everything in the store.


class Item:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity

    def total_price(self):
        return self.quantity * self.price


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self):
        print("\n--- Add New Item ---")
        name = input("Item name: ")
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))

        item = Item(name, quantity, price)
        self.items.append(item)

        print(f"\n'{name}' has been added to Rosalada Sari-Sari Store inventory!")

    def update_quantity(self):
        print("\n--- Update Item Quantity ---")
        name = input("Enter the item name to update: ")

        for item in self.items:
            if item.name.lower() == name.lower():
                new_q = int(input("New quantity: "))
                item.update_quantity(new_q)
                print(f"Quantity updated for '{item.name}'.")
                return

        print("Item not found in the inventory.")

    def display_items(self):
        print("\n--- Rosalada Sari-Sari Store Inventory ---")

        if len(self.items) == 0:
            print("No items yet. The store inventory is empty.")
            return

        for item in self.items:
            print(f"Name: {item.name}")
            print(f"Quantity: {item.quantity}")
            print(f"Price: ₱{item.price}")
            print(f"Total: ₱{item.total_price()}")
            print("--------------------------")

    def calculate_total_inventory_value(self):
        total_value = sum(item.total_price() for item in self.items)
        print(f"\nTotal Inventory Value for Rosalada Sari-Sari Store: ₱{total_value}")


# ------------------------------
# Main Program
# ------------------------------

inventory = Inventory()

print("=======================================")
print("   WELCOME TO ROSALADA SARI-SARI STORE ")
print("         SIMPLE INVENTORY SYSTEM        ")
print("=======================================")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Add Item")
    print("2. Update Quantity")
    print("3. Show All Items")
    print("4. Show Total Inventory Value")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        inventory.add_item()
    elif choice == "2":
        inventory.update_quantity()
    elif choice == "3":
        inventory.display_items()
    elif choice == "4":
        inventory.calculate_total_inventory_value()
    elif choice == "5":
        print("\nThank you for using Rosalada Sari-Sari Store Inventory System!")
        break
    else:
        print("Invalid choice. Please pick 1–5.")

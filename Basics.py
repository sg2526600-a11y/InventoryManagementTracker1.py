# Course: Python Basics (CSC61MD01203) - Semester III
# Project 7: Inventory Management Tuple & List Tracker
# Submitted by:
#   1. Rohit Kumar    (Enrollment No: CUSB2502235019)
#   2. Lakshmi Bharti (Enrollment No: CUSB2502235012)
#   3. Shubham Gupta  (Enrollment No: CUSB2502235020)

# List of tuples storing (product_name, quantity, unit_price)
inventory = [
    ("Notebook", 30, 50.0),
    ("Pen", 100, 10.0),
    ("Marker", 20, 35.0)
]


def display_items(items):
    if not items:
        print("Inventory is empty.")
        return

    print("\n--- Inventory List ---")
    for item in items:
        name, qty, price = item  # Unpack product details
        print(f"Product: {name} | Quantity: {qty} | Unit Price: Rs {price:.2f}")


def add_item():
    name = input("Enter product name: ").strip()
    if name == "":
        print("Product name cannot be empty.")
        return

    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity! Please enter a whole number.")
        return

    if qty < 0:
        print("Quantity cannot be negative.")
        return

    try:
        price = float(input("Enter unit price: "))
    except ValueError:
        print("Invalid unit price! Please enter a valid number.")
        return

    if price < 0:
        print("Unit price cannot be negative.")
        return

    # Update quantity if the product already exists
    for i in range(len(inventory)):
        old_name, old_qty, old_price = inventory[i]
        if old_name.lower() == name.lower():
            new_qty = old_qty + qty
            # Replace the old tuple since tuples are immutable
            inventory[i] = (old_name, new_qty, price)
            print(f"'{old_name}' already exists. Updated quantity to {new_qty} and price to Rs {price:.2f}.")
            return

    item = (name, qty, price)
    inventory.append(item)
    print(f"'{name}' added to inventory.")


def search_item():
    if not inventory:
        print("Inventory is empty.")
        return

    search_name = input("Enter product name to search: ").strip().lower()
    if search_name == "":
        print("Search term cannot be empty.")
        return

    found = False
    for item in inventory:
        name, qty, price = item
        if search_name in name.lower():
            print(f"Found -> Product: {name} | Quantity: {qty} | Unit Price: Rs {price:.2f}")
            found = True

    if not found:
        print("Product not found.")


# Returns the unit price (index 2) for sorting
def get_price(item):
    return item[2]


def sort_items():
    if not inventory:
        print("Inventory is empty.")
        return

    # Sort a copy so the original list order stays intact
    sorted_inventory = inventory.copy()
    sorted_inventory.sort(key=get_price)

    print("\nInventory sorted by price (Low to High):")
    display_items(sorted_inventory)


def main():
    while True:
        print("\n=== Inventory Management Tracker ===")
        print("1. Add Item")
        print("2. Search Product")
        print("3. Sort Items by Price")
        print("4. View All Items")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_item()
        elif choice == "2":
            search_item()
        elif choice == "3":
            sort_items()
        elif choice == "4":
            display_items(inventory)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    main()



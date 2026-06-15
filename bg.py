import csv
import os

INVENTORY_FILE = "inventory.csv"
SALES_FILE = "sales.csv"

class ProductNotFoundError(Exception):
    """Raised when a product ID does not exist in the inventory."""
    pass

class InsufficientStockError(Exception):
    """Raised when the requested sale quantity is greater than available stock."""
    pass

class InvalidInputError(Exception):
    """Raised when the user enters invalid data."""
    pass

def load_inventory():
    """
    Load inventory data from inventory.csv.

    If the file does not exist, load sample products instead.
    Returns a list of product dictionaries.
    """
    inventory = []

    if not os.path.exists(INVENTORY_FILE):
        return get_sample_products()

    try:
        with open(INVENTORY_FILE, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                product = {
                    "id": row["id"],
                    "name": row["name"],
                    "category": row["category"],
                    "price": float(row["price"]),
                    "quantity": int(row["quantity"])
                }
                inventory.append(product)

    except FileNotFoundError:
        print("Inventory file not found. Loading sample products.")
        inventory = get_sample_products()

    except Exception as error:
        print("Error loading inventory:", error)
        inventory = get_sample_products()

    return inventory

def load_sales():
    """
    Load sales transactions from sales.csv.

    If the file does not exist, return an empty sales list.
    Returns a list of sale dictionaries.
    """
    sales = []

    if not os.path.exists(SALES_FILE):
        return sales

    try:
        with open(SALES_FILE, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                sale = {
                    "sale_date": row["sale_date"],
                    "product_id": row["product_id"],
                    "quantity": int(row["quantity"]),
                    "total_revenue": float(row["total_revenue"])
                }
                sales.append(sale)

    except FileNotFoundError:
        print("Sales file not found. Starting with empty sales list.")

    except Exception as error:
        print("Error loading sales:", error)

    return sales

def save_inventory(inventory):
    """
    Save inventory data to inventory.csv.
    """
    try:
        with open(INVENTORY_FILE, mode="w", newline="") as file:
            fieldnames = ["id", "name", "category", "price", "quantity"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for product in inventory:
                writer.writerow(product)

    except Exception as error:
        print("Error saving inventory:", error)

def save_sales(sales):
    """
    Save sales transactions to sales.csv.
    """
    try:
        with open(SALES_FILE, mode="w", newline="") as file:
            fieldnames = ["sale_date", "product_id", "quantity", "total_revenue"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for sale in sales:
                writer.writerow(sale)

    except Exception as error:
        print("Error saving sales:", error)

def get_sample_products():
    """
    Return at least 10 sample products for first-time program use.
    """
    return [
        {"id": "PRD-0001", "name": "Rice 5kg", "category": "Food", "price": 25000.00, "quantity": 20},
        {"id": "PRD-0002", "name": "Sugar 2kg", "category": "Food", "price": 9000.00, "quantity": 15},
        {"id": "PRD-0003", "name": "Cooking Oil 1L", "category": "Food", "price": 12000.00, "quantity": 8},
        {"id": "PRD-0004", "name": "Soap Bar", "category": "Household", "price": 3000.00, "quantity": 30},
        {"id": "PRD-0005", "name": "Toothpaste", "category": "Personal Care", "price": 7000.00, "quantity": 5},
        {"id": "PRD-0006", "name": "Notebook", "category": "Stationery", "price": 2500.00, "quantity": 18},
        {"id": "PRD-0007", "name": "Pen", "category": "Stationery", "price": 1000.00, "quantity": 50},
        {"id": "PRD-0008", "name": "Milk 1L", "category": "Dairy", "price": 6000.00, "quantity": 4},
        {"id": "PRD-0009", "name": "Bread", "category": "Bakery", "price": 5000.00, "quantity": 10},
        {"id": "PRD-0010", "name": "Tea Leaves", "category": "Beverage", "price": 8500.00, "quantity": 6}
    ]

def generate_product_id(inventory):
    """
    Generate a new product ID in the format PRD-XXXX.
    """
    if len(inventory) == 0:
        return "PRD-0001"

    highest_number = 0

    for product in inventory:
        product_number = int(product["id"].split("-")[1])

        if product_number > highest_number:
            highest_number = product_number

    new_number = highest_number + 1
    return f"PRD-{new_number:04d}"

def find_product(inventory, product_id):
    """
    Find and return a product using its Product ID.

    Raises ProductNotFoundError if the product does not exist.
    """
    for product in inventory:
        if product["id"].upper() == product_id.upper():
            return product

    raise ProductNotFoundError("Product ID was not found.")

def get_positive_integer(message):
    """
    Ask the user for a positive integer.
    Used for quantities and restock units.
    """
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                raise InvalidInputError("Value must be greater than zero.")

            return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")

        except InvalidInputError as error:
            print(error)

def get_non_negative_integer(message):
    """
    Ask the user for a zero or positive integer.
    Used for initial stock quantity.
    """
    while True:
        try:
            value = int(input(message))

            if value < 0:
                raise InvalidInputError("Value cannot be negative.")

            return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")

        except InvalidInputError as error:
            print(error)

def get_positive_float(message):
    """
    Ask the user for a positive decimal number.
    Used for product prices.
    """
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                raise InvalidInputError("Price must be greater than zero.")

            return value

        except ValueError:
            print("Invalid input. Please enter a valid price.")

        except InvalidInputError as error:
            print(error)

def get_valid_date(message):
    """
    Ask the user to enter a sale date in DD/MM/YYYY format.

    This function uses basic string validation.
    """
    while True:
        date = input(message).strip()

        parts = date.split("/")

        if len(parts) != 3:
            print("Invalid date format. Use DD/MM/YYYY.")
            continue

        day, month, year = parts

        if not (day.isdigit() and month.isdigit() and year.isdigit()):
            print("Date must contain numbers only.")
            continue

        day = int(day)
        month = int(month)
        year = int(year)

        if year < 2000 or year > 2100:
            print("Invalid year.")
            continue

        if month < 1 or month > 12:
            print("Invalid month.")
            continue

        if day < 1 or day > 31:
            print("Invalid day.")
            continue

        return f"{day:02d}/{month:02d}/{year}"

def add_product(inventory):
    """
    Add a new product to the inventory.
    """
    print("\n--- Add New Product ---")

    product_id = generate_product_id(inventory)

    name = input("Enter product name: ").strip()
    while name == "":
        print("Product name cannot be empty.")
        name = input("Enter product name: ").strip()

    category = input("Enter product category: ").strip()
    while category == "":
        print("Category cannot be empty.")
        category = input("Enter product category: ").strip()

    price = get_positive_float("Enter unit price: ")
    quantity = get_non_negative_integer("Enter quantity in stock: ")

    product = {
        "id": product_id,
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    }

    inventory.append(product)

    print(f"Product added successfully with ID: {product_id}")

def record_sale(inventory, sales):
    """
    Record a sale transaction.

    The function checks if the product exists and if enough stock is available.
    It deducts sold quantity from stock and records the sale.
    """
    print("\n--- Record Sale ---")

    product_id = input("Enter Product ID: ").strip().upper()

    try:
        product = find_product(inventory, product_id)

        print(f"Product found: {product['name']}")
        print(f"Available stock: {product['quantity']}")

        quantity_sold = get_positive_integer("Enter quantity sold: ")

        if quantity_sold > product["quantity"]:
            raise InsufficientStockError("Insufficient stock for this sale.")

        sale_date = get_valid_date("Enter sale date DD/MM/YYYY: ")

        total_revenue = quantity_sold * product["price"]

        product["quantity"] -= quantity_sold

        sale = {
            "sale_date": sale_date,
            "product_id": product["id"],
            "quantity": quantity_sold,
            "total_revenue": total_revenue
        }

        sales.append(sale)

        print("Sale recorded successfully.")
        print(f"Total revenue: {total_revenue:.2f}")

    except ProductNotFoundError as error:
        print(error)

    except InsufficientStockError as error:
        print(error)

def update_stock(inventory):
    """
    Restock an existing product by adding more units.
    """
    print("\n--- Update Stock ---")

    product_id = input("Enter Product ID: ").strip().upper()

    try:
        product = find_product(inventory, product_id)

        print(f"Product found: {product['name']}")
        print(f"Current stock: {product['quantity']}")

        additional_units = get_positive_integer("Enter additional units: ")

        product["quantity"] += additional_units

        print("Stock updated successfully.")
        print(f"New stock level: {product['quantity']}")

    except ProductNotFoundError as error:
        print(error)

def view_inventory(inventory):
    """
    Display all products in a formatted table.
    Products with stock less than or equal to 5 are marked as LOW STOCK.
    """
    print("\n--- Inventory List ---")

    if len(inventory) == 0:
        print("No products available.")
        return

    print("-" * 95)
    print(f"{'ID':<12}{'Name':<25}{'Category':<20}{'Price':<12}{'Stock':<10}{'Status':<15}")
    print("-" * 95)

    for product in inventory:
        status = "LOW STOCK" if product["quantity"] <= 5 else "OK"

        print(
            f"{product['id']:<12}"
            f"{product['name']:<25}"
            f"{product['category']:<20}"
            f"{product['price']:<12.2f}"
            f"{product['quantity']:<10}"
            f"{status:<15}"
        )

    print("-" * 95)

def sales_report(sales):
    """
    Generate a sales report for a specific date.

    Displays all sales transactions on that date, total units sold,
    and total revenue.
    """
    print("\n--- Sales Report ---")

    report_date = get_valid_date("Enter report date DD/MM/YYYY: ")

    matching_sales = []

    for sale in sales:
        if sale["sale_date"] == report_date:
            matching_sales.append(sale)

    if len(matching_sales) == 0:
        print("No sales found for this date.")
        return

    total_units = 0
    total_revenue = 0.0

    print("-" * 75)
    print(f"{'Date':<15}{'Product ID':<15}{'Quantity':<15}{'Revenue':<15}")
    print("-" * 75)

    for sale in matching_sales:
        print(
            f"{sale['sale_date']:<15}"
            f"{sale['product_id']:<15}"
            f"{sale['quantity']:<15}"
            f"{sale['total_revenue']:<15.2f}"
        )

        total_units += sale["quantity"]
        total_revenue += sale["total_revenue"]

    print("-" * 75)
    print(f"Total units sold: {total_units}")
    print(f"Total revenue: {total_revenue:.2f}")

def low_stock_alert(inventory):
    """
    Display all products where quantity is less than or equal to 5.

    Also recommend a restock quantity.
    """
    print("\n--- Low Stock Alert ---")

    low_stock_products = []

    for product in inventory:
        if product["quantity"] <= 5:
            low_stock_products.append(product)

    if len(low_stock_products) == 0:
        print("No low stock products.")
        return

    print("-" * 90)
    print(f"{'ID':<12}{'Name':<25}{'Current Stock':<18}{'Recommended Restock':<20}")
    print("-" * 90)

    for product in low_stock_products:
        recommended_restock = 20 - product["quantity"]

        print(
            f"{product['id']:<12}"
            f"{product['name']:<25}"
            f"{product['quantity']:<18}"
            f"{recommended_restock:<20}"
        )

    print("-" * 90)

def display_menu():
    """
    Display the main menu options.
    """
    print("\n========== Small Business Inventory & Sales System ==========")
    print("1. Add Product")
    print("2. Record Sale")
    print("3. Update Stock")
    print("4. View Inventory")
    print("5. Sales Report")
    print("6. Low Stock Alert")
    print("7. Save and Exit")
    print("=============================================================")

def main():
    """
    Main function that controls the program.

    It loads data, displays the menu, processes user choices,
    and saves data before exit.
    """
    inventory = load_inventory()
    sales = load_sales()

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_product(inventory)

        elif choice == "2":
            record_sale(inventory, sales)

        elif choice == "3":
            update_stock(inventory)

        elif choice == "4":
            view_inventory(inventory)

        elif choice == "5":
            sales_report(sales)

        elif choice == "6":
            low_stock_alert(inventory)

        elif choice == "7":
            save_inventory(inventory)
            save_sales(sales)
            print("Data saved successfully.")
            print("Thank you for using the system.")
            break

        else:
            print("Invalid menu choice. Please select a number from 1 to 7.")

main()


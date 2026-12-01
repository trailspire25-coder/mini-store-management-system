from database import conn, cursor, sqlite3
from supplier_functions import display_suppliers


def add_product():
    display_suppliers()
    cursor.execute("SELECT id, name FROM suppliers ORDER BY id ASC")
    suppliers = cursor.fetchall()

    if not suppliers:
        print("\n[No suppliers found in database]")
        return

    name_input = input("\nProduct name: ").strip()
    if not name_input:
        print("\nError: Product name cannot be empty.")
        return

    # Preserve mixed casing; otherwise, use title case.
    name = name_input if any(c.islower() for c in name_input) and any(c.isupper() for c in name_input) else name_input.title()

    try:
        price = float(input("Product price: "))
        if price < 0:
            print("\nError: Price cannot be negative.")
            return

        stock = int(input("Stock quantity: "))
        if stock < 0:
            print("\nError: Stock cannot be negative.")
            return

        category = input("Category: ").strip().title()

        display_suppliers()
        supplier_id = int(input("Select Supplier ID from above: "))

        # Verify supplier existence.
        cursor.execute("SELECT id FROM suppliers WHERE id = ?", (supplier_id,))
        if not cursor.fetchone():
            print(f"\nError: Supplier ID {supplier_id} does not exist. Product insertion cancelled.")
            return

    except ValueError:
        print("\nError: Invalid input format. Numbers are required for price, stock, and supplier ID.")
        return

    try:
        cursor.execute("""
            INSERT INTO products (name, price, stock, category, supplier_id)
            VALUES (?, ?, ?, ?, ?)
        """, (name, price, stock, category, supplier_id))

        conn.commit()
        print("\nProduct added successfully.")

    except sqlite3.IntegrityError:
        print(f"\nError: A product with the name '{name}' already exists.")


def view_products():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    if not products:
        print("\nNo products found.")
        return

    for product in products:
        print(f"\nID: {product[0]}")
        print(f"Name: {product[1]}")
        print(f"Price: {product[2]:.2f}")
        print(f"Stock: {product[3]}")
        print(f"Category: {product[4]}")
        print(f"Supplier ID: {product[5]}")


def search_products():
    keyword = input("\nSearch Product: ").strip()

    cursor.execute("""
        SELECT * FROM products
        WHERE name LIKE ?
    """, (f"%{keyword}%",))

    products = cursor.fetchall()

    if not products:
        print("\nNo matching product found.")
        return

    for product in products:
        print(f"\nID: {product[0]}")
        print(f"Name: {product[1]}")
        print(f"Price: {product[2]:.2f}")
        print(f"Stock: {product[3]}")
        print(f"Category: {product[4]}")
        print(f"Supplier ID: {product[5]}")


def update_product():
    try:
        product_id = int(input("\nEnter product ID: "))
    except ValueError:
        print("\nInvalid Input.")
        return

    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    product = cursor.fetchone()

    if not product:
        print("\nError: Product not found.")
        return

    while True:
        cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = cursor.fetchone()

        print(f"\n--- Editing Product ID {product[0]} ({product[1]}) ---")
        print("1. Edit Name")
        print("2. Edit Price")
        print("3. Edit Stock")
        print("4. Edit Category")
        print("5. Edit Supplier")
        print("6. Back to Main Menu")

        choice = input("\nSelect field to update: ").strip()

        if choice == "1":
            new_name = input("\nEnter new product name: ").strip()
            try:
                cursor.execute("UPDATE products SET name = ? WHERE id = ?", (new_name, product_id))
                conn.commit()
                print("\nProduct name updated successfully.")
            except sqlite3.IntegrityError:
                print("\nError: Product name already exists.")

        elif choice == "2":
            try:
                new_price = float(input("\nEnter new product price: "))
                if new_price >= 0:
                    cursor.execute("UPDATE products SET price = ? WHERE id = ?", (new_price, product_id))
                    conn.commit()
                    print("\nProduct price updated successfully.")
                else:
                    print("\nProduct price cannot be negative.")
            except ValueError:
                print("\nInvalid price input.")

        elif choice == "3":
            try:
                new_stock = int(input("\nEnter new product stock value: "))
                if new_stock >= 0:
                    cursor.execute("UPDATE products SET stock = ? WHERE id = ?", (new_stock, product_id))
                    conn.commit()
                    print("\nProduct stock value updated successfully.")
                else:
                    print("\nStock cannot be negative.")
            except ValueError:
                print("\nInvalid stock number.")

        elif choice == "4":
            new_category = input("\nEnter new category: ").strip()
            cursor.execute("UPDATE products SET category = ? WHERE id = ?", (new_category, product_id))
            conn.commit()
            print("\nProduct category updated successfully.")

        elif choice == "5":
            display_suppliers()
            try:
                new_sup_id = int(input("\nSelect new Supplier ID: "))
                cursor.execute("SELECT id FROM suppliers WHERE id = ?", (new_sup_id,))
                if cursor.fetchone():
                    cursor.execute("UPDATE products SET supplier_id = ? WHERE id = ?", (new_sup_id, product_id))
                    conn.commit()
                    print("Supplier updated.")
                else:
                    print("Supplier ID does not exist.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "6":
            break
        else:
            print("Invalid choice.")


def delete_product():
    try:
        product_id = int(input("Product ID: "))
    except ValueError:
        print("\nInvalid ID")
        return

    try:
        cursor.execute("""
        DELETE FROM products
        WHERE id = ?
        """, (product_id,))

        conn.commit()
        if cursor.rowcount == 0:
            print("\nProduct not found.")
        else:
            print("\nProduct deleted successfully.")
    except sqlite3.IntegrityError:
        print("\nError: Cannot delete this product because it is linked to past customer orders.")

from database import conn, cursor


def add_supplier():
    display_suppliers()
    supplier_name = input("\nEnter Supplier name: ").strip()

    if not supplier_name:
        print("\nSupplier name cannot be empty.")
        return

    cursor.execute("""
        INSERT OR IGNORE INTO suppliers (name) VALUES (?)
    """, (supplier_name,))
    conn.commit()

    if cursor.rowcount == 0:
        print("\nSupplier already exists.")
        return
    else:
        print("\nSupplier added successfully.")


def display_suppliers():
    cursor.execute("SELECT id, name FROM suppliers ORDER BY id ASC")
    suppliers = cursor.fetchall()
    if not suppliers:
        print("\n[No suppliers found in database]")
        return

    print("\n--- Available Suppliers ---")
    for s_id, s_name in suppliers:
        print(f"ID: {s_id} | Name: {s_name}")
    print("--------------------------")

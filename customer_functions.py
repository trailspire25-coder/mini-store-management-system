from database import conn, cursor

def create_customer():
    name = input("\nEnter Customer name: ").strip()
    email = input("Enter Customer email: ").strip()
    phone = input("Enter Customer number: ").strip()

    cursor.execute("""
        INSERT OR IGNORE INTO customers (name, email, phone)
        VALUES (?, ?, ?)
        """, (name, email, phone))

    conn.commit()
    print("\nCustomer successfully Added")


def display_customers():
    cursor.execute("SELECT * FROM customers ORDER BY id ASC")
    customers = cursor.fetchall()
    if not customers:
        print("\n[No customers found in database]")
        return

    print("\n----------------------- Available Customers ----------------------------")
    for c_id, c_name, c_email, c_number in customers:
        print(f"ID: {c_id} | Name: {c_name} | E-mail: {c_email} | Number: {c_number}")
    print("--" * 36)
    return

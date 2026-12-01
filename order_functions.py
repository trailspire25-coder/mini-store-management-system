from database import conn, cursor, sqlite3, date


def create_order():
    try:
        customer_id = int(input("\nEnter customer ID: "))
        product_id = int(input("Enter product ID: "))
        requested_quantity = int(input("\nEnter quantity : "))
    except ValueError:
        print("\nInvalid Input. Numbers required.")
        return

    if requested_quantity <= 0:
        print("\n Quantity must be greater than 0.")
        return

    cursor.execute("""
        SELECT * FROM customers
        WHERE id = ?
        """, (customer_id,))
    customer = cursor.fetchone()

    if not customer:
        print("\nCustomer not found.")
        return

    cursor.execute("""
        SELECT id, stock, price
        FROM products
        WHERE id = ?
        """, (product_id,))
    product = cursor.fetchone()

    if not product:
        print("\nProduct not found.")
        return

    prod_id, current_stock, unit_price = product

    if current_stock < requested_quantity:
        print("\nNot enough stock available.")
        return

    new_stock = current_stock - requested_quantity
    try:
        order_date = date.today().isoformat()

        cursor.execute("""
            INSERT INTO orders (customer_id, order_date)
            VALUES (?, ?)
        """, (customer_id, order_date))

        new_order_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO order_items (order_id, product_id, quantity, unit_price)
            VALUES (?, ?, ?, ?)
        """, (new_order_id, product_id, requested_quantity, unit_price))

        cursor.execute("""
            UPDATE products
            SET stock = ?
            WHERE id = ?
        """, (new_stock, prod_id))

        conn.commit()
        print("\nOrder created successfully.")

    except sqlite3.Error as e:
        conn.rollback()
        print(f"\nFailed to create order. Database error: {e}")


def view_orders():
    cursor.execute("""
    SELECT orders.id, customers.name, orders.order_date, products.name,
           order_items.quantity, order_items.unit_price
    FROM orders
    JOIN customers ON orders.customer_id = customers.id
    JOIN order_items ON order_items.order_id = orders.id
    JOIN products ON order_items.product_id = products.id
    ORDER BY orders.id DESC
    """)
    orders = cursor.fetchall()

    if not orders:
        print("\nNo orders recorded.")
        return

    print("\n======================= ORDER HISTORY =======================")
    for order_id, customer_name, order_date, product_name, quantity, unit_price in orders:
        total = quantity * unit_price
        print(f"Order #{order_id} | Date: {order_date} | Customer: {customer_name}")
        print(f"   -> Item: {product_name} | Qty: {quantity} | Unit Price: GHS{unit_price:.2f} | Line Total: GHS{total:.2f}")
        print("------------------------------------------------------------")

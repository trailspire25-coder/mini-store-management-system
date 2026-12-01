from database import cursor, sqlite3


def sales_report():
    try:
        print("\n==================== SALES REPORT ====================")

        # Total revenue.
        cursor.execute("SELECT SUM(quantity * unit_price) FROM order_items")
        row = cursor.fetchone()
        total_rev = row[0] if row and row[0] is not None else 0.0
        print(f"Total Store Revenue: GHS {total_rev:,.2f}")
        print("-" * 50)

        # Sales by product.
        print("\n--- Sales by Product (Units Sold) ---")
        cursor.execute("""
            SELECT products.name, SUM(order_items.quantity) AS total_units
            FROM order_items
            JOIN products ON order_items.product_id = products.id
            GROUP BY products.id, products.name
            ORDER BY total_units DESC
        """)
        results = cursor.fetchall()
        if results:
            for name, units in results:
                print(f"{name:<20} {units} units")
        else:
            print("No sales recorded.")

        # Revenue by product.
        print("\n--- Revenue by Product ---")
        cursor.execute("""
            SELECT products.name, SUM(order_items.quantity * order_items.unit_price) AS product_revenue
            FROM order_items
            JOIN products ON order_items.product_id = products.id
            GROUP BY products.id, products.name
            ORDER BY product_revenue DESC
        """)
        results = cursor.fetchall()
        if results:
            for name, rev in results:
                print(f"{name:<20} GHS {rev:,.2f}")
        else:
            print("No sales recorded.")

        # Sales and revenue by category.
        print("\n--- Sales & Revenue by Category ---")
        cursor.execute("""
            SELECT products.category, SUM(order_items.quantity) AS total_units,
                   SUM(order_items.quantity * order_items.unit_price) AS total_revenue
            FROM order_items
            JOIN products ON order_items.product_id = products.id
            GROUP BY products.category
            ORDER BY total_revenue DESC
        """)
        results = cursor.fetchall()
        if results:
            for category, units, rev in results:
                cat_label = category if category else "Uncategorized"
                print(f"{cat_label:<15} {units} units | GHS {rev:,.2f}")
        else:
            print("No sales recorded.")

        # Products above a sales threshold.
        threshold = 5
        print(f"\n--- Top Performers (Sold More Than {threshold} Units) ---")
        cursor.execute("""
            SELECT products.name, SUM(order_items.quantity) AS total_units
            FROM order_items
            JOIN products ON order_items.product_id = products.id
            GROUP BY products.id, products.name
            HAVING total_units > ?
            ORDER BY total_units DESC
        """, (threshold,))
        results = cursor.fetchall()
        if results:
            for name, units in results:
                print(f"{name:<20} {units} units")
        else:
            print(f"No products have sold more than {threshold} units yet.")

        # Inventory stock status.
        print("\n--- Inventory Stock Status ---")
        cursor.execute("""
            SELECT name, stock,
                    CASE
                        WHEN stock = 0 THEN 'OUT OF STOCK'
                        WHEN stock <= 5 THEN 'LOW STOCK'
                        ELSE 'IN STOCK'
                    END AS status
            FROM products
            ORDER BY stock ASC
        """)
        results = cursor.fetchall()
        if results:
            for name, stock, status in results:
                print(f"{name:<20} Stock: {stock:<5} [{status}]")
        else:
            print("No products in database.")

        print("=====================================================\n")

    except sqlite3.Error as e:
        print(f"\nDatabase error: {e}")

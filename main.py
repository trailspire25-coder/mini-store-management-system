from customer_functions import create_customer, display_customers
from order_functions import create_order, view_orders
from product_functions import (
    add_product, view_products, search_products, update_product, delete_product
)
from supplier_functions import add_supplier, display_suppliers
from database import conn
from report_functions import sales_report


def main():
    while True:
        print("""
====== MINI STORE MANAGEMENT SYSTEM ======

1. Add Supplier
2. Add Product
3. View Suppliers
4. View Products
5. Search Products
6. Update Product
7. Delete Products
8. Create Customer
9. View Customers
10. Create Orders
11. View Orders
12. Sales Reports
13. Exit
        """)

        choice = input("\nEnter an option: ")

        if choice == "1":
            add_supplier()
        elif choice == "2":
            add_product()
        elif choice == "3":
            display_suppliers()
        elif choice == "4":
            view_products()
        elif choice == "5":
            search_products()
        elif choice == "6":
            update_product()
        elif choice == "7":
            delete_product()
        elif choice == "8":
            create_customer()
        elif choice == "9":
            display_customers()
        elif choice == "10":
            create_order()
        elif choice == "11":
            view_orders()
        elif choice == "12":
            sales_report()
        elif choice == "13":
            print("\nGoodbye!!!")
            conn.close()
            break
        else:
            print("\nInvalid choice. Try again.")


if __name__ == "__main__":
    main()

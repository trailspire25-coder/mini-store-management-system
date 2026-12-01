# Mini Store Management System

A command-line store management application built with Python and SQLite. It supports basic store operations, relational data management, order processing, inventory updates and SQL-based sales reporting.

## Features

- Supplier management
- Product creation, search, update and deletion
- Inventory quantity tracking
- Customer records
- Order creation with stock validation and stock deduction
- Order history
- Sales reports:
  - Overall revenue
  - Units sold by product
  - Revenue by product
  - Sales and revenue by category
  - Products exceeding a sales threshold
  - Inventory stock-status report

## Technologies

- Python
- SQLite
- SQL
- Relational database design
- Parameterized SQL queries
- Database constraints and foreign keys

## Database structure

The database contains five related tables:

- `suppliers`
- `products`
- `customers`
- `orders`
- `order_items`

The database file (`store.db`) is created automatically when the application starts.

## Requirements

Python 3.10+ (or a compatible Python version). The application uses the Python standard library; no external packages are required.

## Run the application

1. Clone this repository or download the project files.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

## Notes

- This is a learning and portfolio project demonstrating database-backed application logic.
- The command-line interface is designed for local use.
- The database is stored in the project directory.

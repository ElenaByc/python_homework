
import sqlite3

# Connect to the existing SQLite database
with sqlite3.connect("../db/lesson.db") as conn:

    # Enable foreign key constraints
    conn.execute("PRAGMA foreign_keys = 1")

    cursor = conn.cursor()

    # Task 1: Complex JOINs and Aggregation

    # Join orders, line_items, and products to get order details
    cursor.execute("""
        SELECT
            orders.order_id,
            SUM(products.price * line_items.quantity) AS total_price
        FROM orders
        JOIN line_items ON orders.order_id = line_items.order_id
        JOIN products ON line_items.product_id = products.product_id
        GROUP BY orders.order_id
        ORDER BY orders.order_id
        LIMIT 5;
    """)

    # Retrieve and print the results
    results = cursor.fetchall()

    print("------------------------------------------")
    print("Task 1: Total price for the first 5 orders")
    print("------------------------------------------")
    print("Order ID | Total Price")

    for row in results:
        print(row)

    # Task 2: Understanding Subqueries

    # Calculate the average order total for each customer
    cursor.execute("""
        SELECT
            customers.customer_name,
            AVG(order_totals.total_price) AS average_total_price
        FROM customers
        LEFT JOIN (
            SELECT
                orders.customer_id AS customer_id_b,
                SUM(products.price * line_items.quantity) AS total_price
            FROM orders
            JOIN line_items ON orders.order_id = line_items.order_id
            JOIN products ON line_items.product_id = products.product_id
            GROUP BY orders.order_id
        ) AS order_totals
        ON customers.customer_id = order_totals.customer_id_b
        GROUP BY customers.customer_id;
    """)

    # Retrieve and print the results
    results = cursor.fetchall()

    print()
    print("---------------------------------------------")
    print("Task 2: Average order total for each customer")
    print("---------------------------------------------")
    print("Customer Name | Average Order Total")

    for row in results:
        print(f"{row[0]} | {row[1]}")

    
    # Task 3: Insert Transaction Based on Data

    # Retrieve customer ID
    cursor.execute("""
        SELECT customer_id
        FROM customers
        WHERE customer_name = 'Perez and Sons';
    """)
    customer_id = cursor.fetchone()[0]

    # Retrieve employee ID
    cursor.execute("""
        SELECT employee_id
        FROM employees
        WHERE first_name = 'Miranda'
        AND last_name = 'Harris';
    """)
    employee_id = cursor.fetchone()[0]

    # Retrieve the five least expensive products
    cursor.execute("""
        SELECT product_id
        FROM products
        ORDER BY price
        LIMIT 5;
    """)
    product_ids = [row[0] for row in cursor.fetchall()]

    # Create a new order and retrieve its ID
    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date)
        VALUES (?, ?, DATE('now'))
        RETURNING order_id;
    """, (customer_id, employee_id))

    order_id = cursor.fetchone()[0]

    # Add 10 units of each of the five products to the order
    line_items = [(order_id, product_id, 10) for product_id in product_ids]

    cursor.executemany("""
        INSERT INTO line_items (order_id, product_id, quantity)
        VALUES (?, ?, ?);
    """, line_items)

    # Retrieve and display the inserted line items
    cursor.execute("""
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            products.product_name
        FROM line_items
        JOIN products ON line_items.product_id = products.product_id
        WHERE line_items.order_id = ?;
    """, (order_id,))

    results = cursor.fetchall()

    print()
    print("---------------------------------------")
    print("Task 3: Products added to the new order")
    print("---------------------------------------")
    print("Line Item ID | Quantity | Product Name")

    for row in results:
        print(f"{row[0]} | {row[1]} | {row[2]}")

    # Task 4: Aggregation with HAVING

    # Find employees who have handled more than five orders
    cursor.execute("""
        SELECT
            employees.employee_id,
            employees.first_name,
            employees.last_name,
            COUNT(orders.order_id) AS order_count
        FROM employees
        JOIN orders ON employees.employee_id = orders.employee_id
        GROUP BY
            employees.employee_id,
            employees.first_name,
            employees.last_name
        HAVING COUNT(orders.order_id) > 5
        ORDER BY order_count DESC;
    """)

    # Retrieve and print the results
    results = cursor.fetchall()

    print()
    print("-----------------------------------------")
    print("Task 4: Employees with more than 5 orders")
    print("-----------------------------------------")
    print("Employee ID | First Name | Last Name | Order Count")

    for row in results:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
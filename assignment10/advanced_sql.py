
import sqlite3

# Connect to the existing SQLite database
with sqlite3.connect("../db/lesson.db") as conn:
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

    print("Task 1: Total price for the first 5 orders")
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
    print("Task 2: Average order total for each customer")
    print("Customer Name | Average Order Total")

    for row in results:
        print(f"{row[0]} | {row[1]}")
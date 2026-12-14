
import sqlite3

# Task 1: Complex JOINs and Aggregation

# Connect to the existing SQLite database
with sqlite3.connect("../db/lesson.db") as conn:
    cursor = conn.cursor()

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

    for row in results:
        print(row)

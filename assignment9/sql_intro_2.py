
import sqlite3
import pandas as pd

with sqlite3.connect("../db/lesson.db") as conn:
    sql_statement = """
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            products.product_id,
            products.product_name,
            products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
    """

    df = pd.read_sql_query(sql_statement, conn)

    print(df.head())

    # Calculate the total price for each line item
    # df['total'] = df['quantity'] * df['price']
    df.loc[:, 'total'] = df['quantity'] * df['price']

    print()
    print(df.head())

    # Group the dataframe by product id and aggregate the data
    summary_df = df.groupby('product_id').agg({
        'line_item_id': 'count',
        'total': 'sum',
        'product_name': 'first'
    })

    print()
    print(summary_df.head())

    # Sort the summary dataframe by product name
    summary_df = summary_df.sort_values(by='product_name')

    print()
    print(summary_df.head())

    # Save the summary dataframe to a CSV file
    summary_df.to_csv("order_summary.csv")

import sqlite3

try:
    conn = sqlite3.connect("../db/magazines.db")
    print("Database created and connected successfully.")
    conn.close()

except sqlite3.Error as e:
    print(f"Database error: {e}")
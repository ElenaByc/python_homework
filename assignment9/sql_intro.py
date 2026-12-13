import sqlite3

conn = None

try:
    # Task 1: Connect to the database
    conn = sqlite3.connect("../db/magazines.db")
    print("Database created and connected successfully.")

    # Enable foreign key constraint enforcement
    conn.execute("PRAGMA foreign_keys = 1")

    # Task 2: Create publishers table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Task 2: Create magazines table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
        )
    """)

    # Task 2: Create subscribers table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
    """)

    # Task 2: Create subscriptions table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY AUTOINCREMENT,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers(subscriber_id),
            FOREIGN KEY (magazine_id) REFERENCES magazines(magazine_id)
        )
    """)

    print("All tables are ready.")

    # Task 3: Add a publisher if it does not already exist
    def add_publisher(name):
        try:
            cursor = conn.execute(
                "SELECT publisher_id FROM publishers WHERE name = ?",
                (name,)
            )

            if cursor.fetchone() is None:
                conn.execute(
                    "INSERT INTO publishers (name) VALUES (?)",
                    (name,)
                )
                print(f"Publisher added: {name}")
            else:
                print(f"Publisher already exists: {name}")

        except sqlite3.Error as e:
            print(f"Error adding publisher: {e}")

    # Task 3: Add a magazine if it does not already exist
    def add_magazine(name, publisher_id):
        try:
            cursor = conn.execute(
                "SELECT magazine_id FROM magazines WHERE name = ?",
                (name,)
            )

            if cursor.fetchone() is None:
                conn.execute(
                    "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
                    (name, publisher_id)
                )
                print(f"Magazine added: {name}")
            else:
                print(f"Magazine already exists: {name}")

        except sqlite3.Error as e:
            print(f"Error adding magazine: {e}")

    # Task 3: Add a subscriber if the same name and address do not already exist
    def add_subscriber(name, address):
        try:
            cursor = conn.execute(
                "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
                (name, address)
            )

            if cursor.fetchone() is None:
                conn.execute(
                    "INSERT INTO subscribers (name, address) VALUES (?, ?)",
                    (name, address)
                )
                print(f"Subscriber added: {name}")
            else:
                print(f"Subscriber already exists: {name}, {address}")

        except sqlite3.Error as e:
            print(f"Error adding subscriber: {e}")

    # Task 3: Add a subscription if it does not already exist
    def add_subscription(subscriber_id, magazine_id, expiration_date):
        try:
            cursor = conn.execute(
                """SELECT subscription_id FROM subscriptions
                   WHERE subscriber_id = ? AND magazine_id = ?""",
                (subscriber_id, magazine_id)
            )

            if cursor.fetchone() is None:
                conn.execute(
                    """INSERT INTO subscriptions
                       (subscriber_id, magazine_id, expiration_date)
                       VALUES (?, ?, ?)""",
                    (subscriber_id, magazine_id, expiration_date)
                )
                print(f"Subscription added: subscriber {subscriber_id}, magazine {magazine_id}")
            else:
                print(f"Subscription already exists: subscriber {subscriber_id}, magazine {magazine_id}")

        except sqlite3.Error as e:
            print(f"Error adding subscription: {e}")

    # Helper function: Get publisher ID by name
    def get_publisher_id(name):
        cursor = conn.execute(
            "SELECT publisher_id FROM publishers WHERE name = ?",
            (name,)
        )
        result = cursor.fetchone()
        return result[0] if result else None

    # Helper function: Get magazine ID by name
    def get_magazine_id(name):
        cursor = conn.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?",
            (name,)
        )
        result = cursor.fetchone()
        return result[0] if result else None

    # Helper function: Get subscriber ID by name and address
    def get_subscriber_id(name, address):
        cursor = conn.execute(
            "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
            (name, address)
        )
        result = cursor.fetchone()
        return result[0] if result else None

    print("Populating the database with data...")

    # Add publishers
    add_publisher("Publisher_1")
    add_publisher("Publisher_2")
    add_publisher("Publisher_3")

    # Get publisher IDs
    publisher_1_id = get_publisher_id("Publisher_1")
    publisher_2_id = get_publisher_id("Publisher_2")
    publisher_3_id = get_publisher_id("Publisher_3")

    # Add magazines
    add_magazine("Science Weekly", publisher_1_id)
    add_magazine("National Geography", publisher_1_id)
    add_magazine("Tech Today", publisher_2_id)
    add_magazine("Health & Fitness", publisher_2_id)
    add_magazine("Travel World", publisher_3_id)
    add_magazine("Nature Magazine", publisher_3_id)

    # Get magazine IDs
    science_weekly_id = get_magazine_id("Science Weekly")
    national_geography_id = get_magazine_id("National Geography")
    tech_today_id = get_magazine_id("Tech Today")
    health_fitness_id = get_magazine_id("Health & Fitness")
    travel_world_id = get_magazine_id("Travel World")
    nature_magazine_id = get_magazine_id("Nature Magazine")

    # Add subscribers
    add_subscriber("John Doe", "123 Main St, Anytown, USA")
    add_subscriber("Jane Smith", "456 Oak Ave, Othertown, USA")
    add_subscriber("Alice Johnson", "789 Pine Rd, Thirdcity, USA")
    add_subscriber("Bob Brown", "321 Elm St, Fourthcity, USA")
    add_subscriber("Charlie Davis", "654 Maple St, Fifthcity, USA")
    add_subscriber("Diana White", "987 Birch Rd, Sixcity, USA")
    add_subscriber("Ethan Green", "246 Redwood St, Seventhcity, USA")
    add_subscriber("Fiona Black", "135 Walnut St, Eighthcity, USA")
    add_subscriber("George Gray", "864 Sycamore St, Ninthcity, USA")
    add_subscriber("John Doe", "523 Cedar St, Tenthcity, USA") # Same name, different address

    # Get subscriber IDs
    john_doe_id = get_subscriber_id("John Doe", "123 Main St, Anytown, USA")
    jane_smith_id = get_subscriber_id("Jane Smith", "456 Oak Ave, Othertown, USA")
    alice_johnson_id = get_subscriber_id("Alice Johnson", "789 Pine Rd, Thirdcity, USA")
    bob_brown_id = get_subscriber_id("Bob Brown", "321 Elm St, Fourthcity, USA")
    charlie_davis_id = get_subscriber_id("Charlie Davis", "654 Maple St, Fifthcity, USA")
    diana_white_id = get_subscriber_id("Diana White", "987 Birch Rd, Sixcity, USA")
    ethan_green_id = get_subscriber_id("Ethan Green", "246 Redwood St, Seventhcity, USA")
    fiona_black_id = get_subscriber_id("Fiona Black", "135 Walnut St, Eighthcity, USA")
    george_gray_id = get_subscriber_id("George Gray", "864 Sycamore St, Ninthcity, USA")
    john_doe_2_id = get_subscriber_id("John Doe", "523 Cedar St, Tenthcity, USA")

    # Add subscriptions
    add_subscription(john_doe_id, science_weekly_id, "2027-12-31")
    add_subscription(john_doe_2_id, national_geography_id, "2027-09-30")
    add_subscription(jane_smith_id, tech_today_id, "2027-06-30")
    add_subscription(alice_johnson_id, national_geography_id, "2027-09-30")
    add_subscription(bob_brown_id, health_fitness_id, "2027-11-30")
    add_subscription(charlie_davis_id, travel_world_id, "2028-01-31")
    add_subscription(diana_white_id, nature_magazine_id, "2027-08-31")

    # Save changes to the database
    conn.commit()

    # Task 4: Retrieve all information from the subscribers table
    print()
    print("-------------------------------------------")
    print("All subscribers:")
    print("-------------------------------------------")
    cursor = conn.execute("SELECT * FROM subscribers")
    for row in cursor:
        print(row)

    # Task 4: Retrieve all magazines sorted by name
    print()
    print("-------------------------------------------")
    print("All magazines sorted by name:")
    print("-------------------------------------------")
    cursor = conn.execute("SELECT * FROM magazines ORDER BY name")
    for row in cursor:
        print(row)

    # Task 4: find magazines for a particular publisher (JOIN)
    print()
    publisher_name = "Publisher_1"
    print("-------------------------------------------")
    print(f"All magazines for publisher {publisher_name}:")
    print("-------------------------------------------")
    cursor = conn.execute(
        "SELECT magazines.name FROM magazines "
        "JOIN publishers ON magazines.publisher_id = publishers.publisher_id "
        "WHERE publishers.name = ?",
        (publisher_name,)
    )
    for row in cursor:
        print(row)

except sqlite3.Error as e:
    print(f"Database error: {e}")

finally:
    # Close the database connection if it was opened
    if conn is not None:
        conn.close()

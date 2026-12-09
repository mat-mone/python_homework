import sqlite3

def add_publisher(cursor, name):
    try:
        cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name,))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_magazine(cursor, name, publisher_id):
    try:
        cursor.execute("INSERT INTO magazines (name, publisher_id) VALUES (?, ?)", (name, publisher_id))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_subscriber(cursor, name, address):
    cursor.execute("SELECT * FROM subscribers WHERE name = ? AND address = ?", (name, address))
    results = cursor.fetchall()

    if len(results) > 0:
        print(f"{name} at {address} is already in the database.")
        return

    cursor.execute("INSERT INTO subscribers (name, address) VALUES (?, ?)", (name, address))

def add_subscription(cursor, subscriber_id, magazine_id, expiration_date):
    cursor.execute("SELECT * FROM subscriptions WHERE subscriber_id = ? AND magazine_id = ?", (subscriber_id, magazine_id))
    results = cursor.fetchall()

    if len(results) > 0:
        print("Subscription already exists")
        return

    cursor.execute("INSERT INTO subscriptions (subscriber_id, magazine_id, expiration_date) VALUES (?, ?, ?)", (subscriber_id, magazine_id, expiration_date))

try:
    with  sqlite3.connect("../db/magazines.db") as conn:
        conn.execute("PRAGMA foreign_keys = 1")
        print("Database created and connected successfully.")

        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id)
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers(subscriber_id),
            FOREIGN KEY (magazine_id) REFERENCES magazines(magazine_id)
        )
        """)

        print("Tables created successfully.")

        # add data

        add_publisher(cursor, "Dominion Publishing House")
        add_publisher(cursor, "Loveworld")
        add_publisher(cursor, "Independent Media")

        add_magazine(cursor, "The Faith Trumpet", 1)
        add_magazine(cursor, "Rhapsody of Realities", 1)
        add_magazine(cursor, "Forbes Africa", 3)

        add_subscriber(cursor, "Taiwo Awoniyi", "10 Downing Street")
        add_subscriber(cursor, "John Adams", "1600 Pennsylvania Avenue")
        add_subscriber(cursor, "Jaci Velasquez", "25 Music Square West")

        add_subscription(cursor, 1, 1, "2027-10-31")
        add_subscription(cursor, 2, 2, "2027-11-30")
        add_subscription(cursor, 3, 3, "2027-12-31")

        conn.commit()
        print("Data inserted successfully.")

        # write query to retrieve all information from the subscribers table
        print("\nAll subscribers:")

        cursor.execute("SELECT * FROM subscribers")
        results = cursor.fetchall()

        for row in results:
            print(row)
        
        # write query to retrieve all magazines sorted by name
        print("\nMagazines sorted by name:")
        
        cursor.execute("SELECT * FROM magazines ORDER BY name")
        results = cursor.fetchall()
        
        for row in results:
            print(row)

        # write query to find magazines for a particular publisher
        print("\nMagazines published by Dominion Publishing House:")
                
        cursor.execute("""
            SELECT magazines.name, publishers.name
            FROM magazines
            JOIN publishers
            ON magazines.publisher_id = publishers.publisher_id
            WHERE publishers.name = "Dominion Publishing House"
        """)
        
        results = cursor.fetchall()
                
        for row in results:
            print(row)

except sqlite3.Error as e:
    print(f"database connection error: {e}")

conn.close()
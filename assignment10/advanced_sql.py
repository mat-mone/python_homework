import sqlite3

# Task 1: Complex JOINs with Aggregation
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

query = """
SELECT 
    orders.order_id,
    SUM(products.price * line_items.quantity) AS total_price
FROM orders
JOIN line_items
ON orders.order_id = line_items.order_id
JOIN products
ON line_items.product_id = products.product_id
GROUP BY orders.order_id
ORDER BY orders.order_id
LIMIT 5;
"""

cursor.execute(query)

results = cursor.fetchall()

print("order_id, total_price:")
for row in results:
    print(row)

conn.close()

# Task 2: Understanding Subqueries
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

query = """
SELECT
	customers.customer_name,
	AVG(order_totals.total_price) AS average_total_price
FROM customers
LEFT JOIN (
	SELECT
		orders.customer_id AS customer_id_b,
		SUM(products.price * line_items.quantity) AS total_price
	FROM orders
	JOIN line_items
	ON orders.order_id = line_items.order_id
	JOIN products
	ON line_items.product_id = products.product_id
	GROUP BY orders.order_id
) AS order_totals
ON customers.customer_id = order_totals.customer_id_b
GROUP BY customers.customer_id
ORDER BY customers.customer_id;
"""

cursor.execute(query)

results = cursor.fetchall()

print("\ncustomer_name, average_total_price:")
for row in results:
    print(row)

conn.close()

# Task 3: An Insert Transaction Based on Data
conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")

cursor = conn.cursor()

try:
    # retrieve customer_id for "Perez and Sons"
    cursor.execute("""
		SELECT customer_id
        FROM customers
        WHERE customer_name = 'Perez and Sons'
	""")

    customer_id = cursor.fetchone()[0]

	# retrieve employee_id for "Miranda Harris"
    cursor.execute("""
		SELECT employee_id
        FROM employees
        WHERE first_name = ?
        AND last_name = ?
	""", ("Miranda", "Harris"))

    employee_id = cursor.fetchone()[0]

	# retrieve the 5 least expensive products
    cursor.execute("""
		SELECT product_id
        FROM products
        ORDER BY price
        LIMIT 5
	""")

    products = cursor.fetchall()

	# begin transaction
    conn.execute("begin transaction")

	# create order
    cursor.execute("""
		INSERT INTO orders (
			customer_id,
            employee_id
        )
        VALUES (?, ?)
	""", (customer_id, employee_id))

    order_id = cursor.lastrowid

	# create line items
    for product in products:
        product_id = product[0]
        
        cursor.execute("""
			INSERT INTO line_items (
				order_id,
				product_id,
				quantity
			)
			VALUES (?, ?, ?)
		""", (order_id, product_id, 10))

    conn.commit()

	# display results
    cursor.execute("""
		SELECT
			line_items.line_item_id,
			line_items.quantity,
			products.product_name
		FROM line_items
		JOIN products
		ON line_items.product_id = products.product_id
		WHERE line_items.order_id = ?
		ORDER BY line_items.line_item_id
	""", (order_id,))

    results = cursor.fetchall()

    print(f"\nOrder ID: {order_id}")

    print("\nline_item_id, quantity, product_name:")
    for line_item_id, quantity, product_name in results:
        print(line_item_id, quantity, product_name)

except Exception as e:
	conn.rollback()
	print("Error:", e)

finally:
	conn.close()

# Task 4: Aggregation with HAVING
conn = sqlite3.connect("../db/lesson.db")
cursor = conn.cursor()

cursor.execute("""
	SELECT
	employees.employee_id,
	employees.first_name,
	employees.last_name,
	COUNT(orders.order_id) AS order_count
FROM employees
JOIN orders
ON employees.employee_id = orders.employee_id
GROUP BY
	employees.employee_id,
	employees.first_name,
	employees.last_name
HAVING COUNT(orders.order_id) > 5;
""")

results = cursor.fetchall()

print("\nemployee_id, first_name, last_name, order_count:")
for employee_id, first_name, last_name, order_count in results:
    print(f"{employee_id}, {first_name} {last_name}, {order_count}")

conn.close()
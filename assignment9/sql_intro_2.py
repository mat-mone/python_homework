import sqlite3
import pandas as pd

try:
    # connect to database
    with sqlite3.connect("../db/lesson.db") as conn:
        print("Database connected successfully.")

        # SQL query with JOIN
        query = """
        SELECT line_items.line_item_id, line_items.quantity, line_items.product_id, products.product_name, products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
        """

        # read data into DataFrame
        df = pd.read_sql_query(query, conn)

        # print first 5 rows
        print("DataFrame summary:")
        print(df.head())

        # add total column
        df["total"] = df["quantity"] * df["price"]

        # print first 5 rows
        print("\nDataFrame summary with total column:")
        print(df.head())

        # group by product_id
        summary_df = (
            df.groupby("product_id").agg({
                "line_item_id": "count",
                "total": "sum",
                "product_name": "first"
            })
            .reset_index()
        )

        # print first 5 rows
        print("\nGrouped DataFrame:")
        print(summary_df.head())

        # sort by product_name
        summary_df = summary_df.sort_values("product_name")

        # print first 5 rows
        print("\nSorted DataFrame:")
        print(summary_df.head())

        # write to csv
        summary_df.to_csv("order_summary.csv", index=False)

        print("\norder_summary.csv created successfully.")

except sqlite3.Error as e:
    print(f"error: {e}")

conn.close()